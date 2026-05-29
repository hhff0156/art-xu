import { ChatView } from "../../components/ChatView";

export default async function SkillPage({
  params,
}: {
  params: Promise<{ skill: string }>;
}) {
  const { skill } = await params;
  return <ChatView skill={skill} />;
}
