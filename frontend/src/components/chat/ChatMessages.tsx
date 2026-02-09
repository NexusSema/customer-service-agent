import { Bot } from 'lucide-react';
import type { Message as MessageType } from '../../types/message';
import { Message } from './Message';
import { TypingIndicator } from './TypingIndicator';
import { useAutoScroll } from '../../hooks/useAutoScroll';

interface ChatMessagesProps {
  messages: MessageType[];
  isStreaming: boolean;
}

export function ChatMessages({ messages, isStreaming }: ChatMessagesProps) {
  const scrollRef = useAutoScroll<HTMLDivElement>([messages, isStreaming]);

  return (
    <div
      ref={scrollRef}
      className="flex-1 overflow-y-auto px-4 py-6"
      style={{ scrollBehavior: 'smooth' }}
    >
      <div className="mx-auto max-w-4xl space-y-4">
        {messages.length === 0 ? (
          <div className="flex h-full flex-col items-center justify-center text-center">
            <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-full bg-primary-100">
              <Bot className="h-8 w-8 text-primary-600" />
            </div>
            <h2 className="mb-2 text-xl font-semibold text-gray-900">
              Welcome to Customer Service
            </h2>
            <p className="text-gray-600">
              Ask me anything about our products, services, or policies.
            </p>
          </div>
        ) : (
          <>
            {messages.map((message) => (
              <Message key={message.id} message={message} />
            ))}
            {isStreaming && <TypingIndicator />}
          </>
        )}
      </div>
    </div>
  );
}
