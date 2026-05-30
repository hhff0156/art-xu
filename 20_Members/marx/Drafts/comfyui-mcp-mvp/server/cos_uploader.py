"""cos_uploader.py — Tencent COS uploader.

Reuses the same bucket as vault-media. All comfyui-local outputs go under
prefix `obsidian-media/comfyui-local/` so they're easy to grep/lifecycle later.

URL shape (matches vault-media):
  https://{bucket}-{appid}.cos.{region}.myqcloud.com/obsidian-media/comfyui-local/{filename}

Auth: uses Tencent COS SecretId/SecretKey from config.yaml.
"""
from __future__ import annotations

import asyncio
import logging
from concurrent.futures import ThreadPoolExecutor
from typing import Optional

from qcloud_cos import CosConfig, CosS3Client

log = logging.getLogger("comfyui-mcp.cos")


class CosUploader:
    def __init__(
        self,
        region: str,
        secret_id: str,
        secret_key: str,
        bucket: str,
        url_template: Optional[str] = None,
        prefix: str = "obsidian-media",
    ):
        self.region = region
        self.bucket = bucket
        self.prefix = prefix.rstrip("/")
        self.url_template = url_template or (
            f"https://{bucket}.cos.{region}.myqcloud.com/{{key}}"
        )
        config = CosConfig(Region=region, SecretId=secret_id, SecretKey=secret_key)
        self.client = CosS3Client(config)
        self._executor = ThreadPoolExecutor(max_workers=4)

    async def upload_bytes(
        self,
        data: bytes,
        filename: str,
        content_type: str = "image/png",
    ) -> str:
        """Upload bytes to COS, return the public URL.

        `filename` may be a path-like 'comfyui-local/job-img-001.png'.
        Will be prefixed with self.prefix.
        """
        key = f"{self.prefix}/{filename.lstrip('/')}"

        loop = asyncio.get_event_loop()

        def _do_upload():
            return self.client.put_object(
                Bucket=self.bucket,
                Body=data,
                Key=key,
                ContentType=content_type,
                # ACL inherits the bucket's default (public-read for trbucket).
            )

        await loop.run_in_executor(self._executor, _do_upload)
        url = self.url_template.format(key=key)
        log.info("Uploaded %s (%d bytes) → %s", key, len(data), url)
        return url

    async def upload_file(self, local_path: str, key_name: str) -> str:
        with open(local_path, "rb") as f:
            data = f.read()
        return await self.upload_bytes(data, key_name)
