import { Bot, RotateCcw } from 'lucide-react';
import { Button } from '../ui/Button';

interface ChatHeaderProps {
  onNewChat: () => void;
}

export function ChatHeader({ onNewChat }: ChatHeaderProps) {
  return (
    <div className="border-b border-gray-200 bg-white px-4 py-3">
      <div className="mx-auto flex max-w-4xl items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-full bg-primary-100">
            <Bot className="h-6 w-6 text-primary-600" />
          </div>
          <div>
            <h1 className="text-lg font-semibold text-gray-900">
              Customer Service Agent
            </h1>
            <p className="text-sm text-gray-500">AI-powered support</p>
          </div>
        </div>

        <Button
          variant="ghost"
          size="sm"
          onClick={onNewChat}
          className="flex items-center gap-2"
        >
          <RotateCcw className="h-4 w-4" />
          New Chat
        </Button>
      </div>
    </div>
  );
}
