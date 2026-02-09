import { FileText } from 'lucide-react';
import type { Citation } from '../../types/api';
import { formatRelevanceScore } from '../../utils/formatters';

interface CitationCardProps {
  citation: Citation;
  number: number;
}

export function CitationCard({ citation, number }: CitationCardProps) {
  return (
    <div className="group rounded-lg border border-gray-200 bg-white p-3 transition-shadow hover:shadow-md">
      <div className="flex items-start gap-3">
        <div className="flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-primary-100 text-xs font-semibold text-primary-700">
          {number}
        </div>
        <div className="flex-1">
          <div className="mb-1 flex items-center gap-2">
            <FileText className="h-4 w-4 text-gray-500" />
            <h4 className="font-medium text-gray-900">{citation.source_name}</h4>
          </div>
          <p className="mb-2 text-sm text-gray-600">{citation.section}</p>
          <div className="flex items-center gap-2">
            <div className="h-1.5 flex-1 overflow-hidden rounded-full bg-gray-200">
              <div
                className="h-full bg-primary-600 transition-all duration-300"
                style={{ width: `${citation.relevance_score * 100}%` }}
              />
            </div>
            <span className="text-xs font-medium text-gray-700">
              {formatRelevanceScore(citation.relevance_score)}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}
