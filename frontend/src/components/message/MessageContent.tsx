interface MessageContentProps {
  content: string;
}

export function MessageContent({ content }: MessageContentProps) {
  return (
    <div className="prose prose-sm max-w-none text-gray-900">
      <p className="whitespace-pre-wrap">{content}</p>
    </div>
  );
}
