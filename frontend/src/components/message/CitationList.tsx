import { useState } from 'react';
import { ChevronDown, ChevronUp } from 'lucide-react';
import type { Citation } from '../../types/api';
import { CitationCard } from './CitationCard';

interface CitationListProps {
  citations: Citation[];
}

export function CitationList({ citations }: CitationListProps) {
  const [isExpanded, setIsExpanded] = useState(false);

  if (!citations || citations.length === 0) return null;

  return (
    <div className="mt-3 border-t border-gray-200 pt-3">
      <button
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex w-full items-center justify-between text-sm font-medium text-gray-700 hover:text-gray-900"
      >
        <span>{citations.length} Source{citations.length > 1 ? 's' : ''}</span>
        {isExpanded ? (
          <ChevronUp className="h-4 w-4" />
        ) : (
          <ChevronDown className="h-4 w-4" />
        )}
      </button>
      {isExpanded && (
        <div className="mt-3 space-y-2">
          {citations.map((citation, index) => (
            <CitationCard
              key={`${citation.document_id}-${index}`}
              citation={citation}
              number={index + 1}
            />
          ))}
        </div>
      )}
    </div>
  );
}
