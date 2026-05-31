import { createContext } from "react";
import type { MediaItem } from "../MediaLightbox";

/** Actions a custom node may call back into the canvas. Provided by CanvasTab. */
export interface CanvasActions {
  runNode: (id: string) => void;
  /** Open the shared full-screen media player/lightbox for a node result. */
  openMedia: (item: MediaItem) => void;
}

export const CanvasActionsContext = createContext<CanvasActions>({
  runNode: () => {},
  openMedia: () => {},
});
