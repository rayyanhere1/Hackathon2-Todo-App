"use client";

import { useState } from "react";

interface Task {
  id: string;
  title: string;
  description: string | null;
  is_completed: boolean;
  created_at: string;
}

interface TaskCardProps {
  task: Task;
  onToggle: (id: string, isCompleted: boolean) => void;
  onDelete: (id: string) => void;
}

export default function TaskCard({ task, onToggle, onDelete }: TaskCardProps) {
  const [isHovered, setIsHovered] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);
  const [isExpanded, setIsExpanded] = useState(false);
  const [isCompletedAnim, setIsCompletedAnim] = useState(task.is_completed);

  const handleToggle = () => {
    setIsCompletedAnim(!isCompletedAnim);
    onToggle(task.id, !task.is_completed);
  };

  const handleDelete = () => {
    setIsDeleting(true);
    setTimeout(() => onDelete(task.id), 300);
  };

  return (
    <div
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
      className={`relative group transition-all duration-500 ${
        isDeleting
          ? "opacity-0 transform scale-95"
          : "opacity-100 transform scale-100"
      }`}
    >
      {/* Background gradient blob */}
      <div
        className={`absolute inset-0 bg-gradient-to-r from-violet-100/50 via-fuchsia-100/50 to-pink-100/50 rounded-2xl transition-opacity duration-500 ${
          isHovered ? "opacity-100" : "opacity-0"
        }`}
      />

      {/* Card */}
      <div
        className={`relative bg-white rounded-2xl shadow-lg shadow-gray-100/50 border border-gray-100 overflow-hidden transition-all duration-500 ${
          isHovered
            ? "shadow-xl shadow-violet-200/50 border-violet-200"
            : ""
        }`}
      >
        <div className="flex items-start p-5 gap-4">
          {/* Animated Checkbox */}
          <div className="relative flex-shrink-0 mt-1">
            {/* Glow effect */}
            <div
              className={`absolute inset-0 bg-gradient-to-r from-violet-500 to-fuchsia-500 rounded-full blur-md transition-opacity duration-300 ${
                isCompletedAnim ? "opacity-50" : "opacity-0"
              }`}
            />
            <label
              className="relative cursor-pointer block"
              htmlFor={`task-${task.id}`}
            >
              <input
                type="checkbox"
                id={`task-${task.id}`}
                checked={isCompletedAnim}
                onChange={handleToggle}
                className="sr-only"
                aria-label={`Mark task "${task.title}" as ${
                  isCompletedAnim ? "incomplete" : "complete"
                }`}
              />
              <div
                className={`w-7 h-7 rounded-xl border-2 flex items-center justify-center transition-all duration-300 ${
                  isCompletedAnim
                    ? "bg-gradient-to-r from-violet-500 to-fuchsia-500 border-transparent"
                    : "border-gray-300 hover:border-violet-400 bg-white"
                }`}
              >
                {isCompletedAnim && (
                  <svg
                    className="w-4 h-4 text-white animate-scale-in"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                    strokeWidth={3}
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      d="M5 13l4 4L19 7"
                    />
                  </svg>
                )}
              </div>
            </label>
          </div>

          {/* Task Content */}
          <div className="flex-grow min-w-0">
            <p
              className={`text-base font-medium transition-all duration-500 truncate ${
                isCompletedAnim
                  ? "text-gray-400 line-through decoration-2 decoration-violet-300"
                  : "text-gray-800"
              }`}
            >
              {task.title}
            </p>

            {/* Description */}
            {task.description && (
              <div className="mt-2">
                <button
                  onClick={() => setIsExpanded(!isExpanded)}
                  className="flex items-center gap-1 text-xs text-gray-500 hover:text-violet-600 transition-colors"
                >
                  <svg
                    className={`w-4 h-4 transition-transform duration-300 ${
                      isExpanded ? "rotate-180" : ""
                    }`}
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                    strokeWidth={2}
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      d="M19 9l-7 7-7-7"
                    />
                  </svg>
                  {isExpanded ? "Hide" : "Show"} description
                </button>
                <div
                  className={`overflow-hidden transition-all duration-300 ${
                    isExpanded ? "max-h-40 opacity-100 mt-2" : "max-h-0 opacity-0"
                  }`}
                >
                  <p
                    className={`text-sm ${
                      isCompletedAnim ? "text-gray-300" : "text-gray-500"
                    }`}
                  >
                    {task.description}
                  </p>
                </div>
              </div>
            )}

            {/* Meta info */}
            <div className="flex items-center gap-3 mt-3">
              <span
                className={`text-xs font-medium px-2.5 py-0.5 rounded-full transition-all duration-300 ${
                  isCompletedAnim
                    ? "bg-violet-100 text-violet-600"
                    : "bg-emerald-100 text-emerald-600"
                }`}
              >
                {isCompletedAnim ? "Completed" : "Pending"}
              </span>
              <span className="text-xs text-gray-400">
                {new Date(task.created_at).toLocaleDateString("en-US", {
                  month: "short",
                  day: "numeric",
                  hour: "2-digit",
                  minute: "2-digit",
                })}
              </span>
            </div>
          </div>

          {/* Delete Button */}
          <button
            onClick={handleDelete}
            className={`relative flex-shrink-0 p-2.5 rounded-xl text-gray-400 hover:text-red-500 hover:bg-red-50 transition-all duration-300 ${
              isHovered ? "opacity-100 transform scale-100" : "opacity-60"
            }`}
            style={{
              transform: isHovered ? "scale(1)" : "scale(0.9)",
            }}
            aria-label="Delete task"
          >
            {/* Background on hover */}
            <div className="absolute inset-0 bg-red-50 rounded-xl opacity-0 transition-opacity duration-300 group-hover:opacity-100" />

            <svg
              className="relative w-5 h-5 transition-transform duration-300 hover:rotate-90"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
              strokeWidth={2}
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
              />
            </svg>
          </button>
        </div>

        {/* Progress bar */}
        <div className="h-0.5 bg-gray-100">
          <div
            className={`h-full bg-gradient-to-r from-violet-500 to-fuchsia-500 transition-all duration-500 ${
              isCompletedAnim ? "w-full" : "w-0"
            }`}
          />
        </div>
      </div>
    </div>
  );
}
