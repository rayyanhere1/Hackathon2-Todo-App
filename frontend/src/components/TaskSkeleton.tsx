"use client";

export default function TaskSkeleton() {
  return (
    <div className="relative bg-white rounded-2xl shadow-lg shadow-gray-100/50 border border-gray-100 overflow-hidden animate-pulse">
      <div className="flex items-center p-5 gap-4">
        {/* Skeleton checkbox */}
        <div className="w-7 h-7 bg-gray-200 rounded-xl flex-shrink-0" />

        {/* Skeleton content */}
        <div className="flex-grow min-w-0">
          <div className="h-5 bg-gray-200 rounded-lg w-3/4 mb-3" />
          <div className="flex items-center gap-3">
            <div className="h-5 w-16 bg-gray-100 rounded-full" />
            <div className="h-4 w-24 bg-gray-100 rounded" />
          </div>
        </div>

        {/* Skeleton delete button */}
        <div className="w-10 h-10 bg-gray-100 rounded-xl flex-shrink-0" />
      </div>

      {/* Skeleton progress bar */}
      <div className="h-0.5 bg-gray-100">
        <div className="h-full bg-gray-200 w-1/3" />
      </div>
    </div>
  );
}
