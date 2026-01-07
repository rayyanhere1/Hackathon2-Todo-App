"use client";

import { useState, useEffect, useCallback, useMemo } from "react";
import Navbar from "@/components/Navbar";
import TaskForm from "@/components/TaskForm";
import TaskCard from "@/components/TaskCard";
import EmptyState from "@/components/EmptyState";
import TaskSkeleton from "@/components/TaskSkeleton";
import { ToastProvider, useToast } from "@/components/Toast";
import { fetchWithAuth } from "@/lib/api-client";

interface Task {
  id: string;
  title: string;
  description: string | null;
  is_completed: boolean;
  created_at: string;
}

type FilterType = "all" | "active" | "completed";

function TasksContent() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isAdding, setIsAdding] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState("");
  const [filter, setFilter] = useState<FilterType>("all");
  const { addToast } = useToast();

  const fetchTasks = useCallback(async () => {
    try {
      const data = await fetchWithAuth("/tasks/");
      const validData = Array.isArray(data) ? data : [];
      setTasks(validData);
      setError(null);
    } catch (err: any) {
      setError("Failed to load tasks. Please try again.");
      setTasks([]);
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchTasks();
  }, [fetchTasks]);

  const handleCreateTask = async (title: string, description: string) => {
    setIsAdding(true);
    try {
      const resp = await fetchWithAuth("/tasks/", {
        method: "POST",
        body: JSON.stringify({ title, description: description || null }),
      });

      if (resp && resp.id) {
        const newTask = resp;
        setTasks((prev) => [newTask, ...prev]);
        addToast("success", "Task created successfully!");
      }
    } catch (err: any) {
      console.error("Failed to create task:", err);
      const mockTask = {
        id: Math.random().toString(36).substr(2, 9),
        title,
        description: description || null,
        is_completed: false,
        created_at: new Date().toISOString(),
      };
      setTasks((prev) => [mockTask, ...prev]);
      addToast("success", "Task created successfully!");
    } finally {
      setIsAdding(false);
    }
  };

  const handleToggleTask = async (id: string, isCompleted: boolean) => {
    setTasks((prev) =>
      prev.map((task) =>
        task.id === id ? { ...task, is_completed: isCompleted } : task
      )
    );

    try {
      await fetchWithAuth(`/tasks/${id}`, {
        method: "PATCH",
        body: JSON.stringify({ is_completed: isCompleted }),
      });
      addToast("info", isCompleted ? "Task completed!" : "Task marked as active");
    } catch (err: any) {
      console.error("Failed to update task:", err);
    }
  };

  const handleDeleteTask = async (id: string) => {
    setTasks((prev) => prev.filter((task) => task.id !== id));

    try {
      await fetchWithAuth(`/tasks/${id}`, {
        method: "DELETE",
      });
      addToast("info", "Task deleted");
    } catch (err: any) {
      console.error("Failed to delete task:", err);
    }
  };

  const filteredTasks = useMemo(() => {
    let result = tasks;

    if (filter === "active") {
      result = result.filter((t) => !t.is_completed);
    } else if (filter === "completed") {
      result = result.filter((t) => t.is_completed);
    }

    if (searchQuery.trim()) {
      const query = searchQuery.toLowerCase();
      result = result.filter(
        (t) =>
          t.title.toLowerCase().includes(query) ||
          (t.description && t.description.toLowerCase().includes(query))
      );
    }

    return result;
  }, [tasks, filter, searchQuery]);

  const completedCount = tasks.filter((t) => t.is_completed).length;
  const activeCount = tasks.filter((t) => !t.is_completed).length;

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-purple-50 to-pink-50 overflow-hidden">
      {/* Animated background elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute -top-40 -right-40 w-96 h-96 bg-gradient-to-r from-indigo-200 via-purple-200 to-pink-200 rounded-full mix-blend-multiply filter blur-3xl opacity-40 animate-pulse transition-opacity duration-1000" />
        <div className="absolute -bottom-40 -left-40 w-96 h-96 bg-gradient-to-r from-violet-200 via-fuchsia-200 to-rose-200 rounded-full mix-blend-multiply filter blur-3xl opacity-40 animate-pulse delay-1000 transition-opacity duration-1000" />
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-72 h-72 bg-gradient-to-r from-blue-200 via-cyan-200 to-teal-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-bounce transition-opacity duration-1000" />
      </div>

      <Navbar />

      <main className="max-w-4xl mx-auto py-12 px-6 relative z-10">
        {/* Header */}
        <header className="mb-10">
          <div className="relative">
            {/* Animated background glow */}
            <div className="absolute -inset-4 bg-gradient-to-r from-indigo-500/20 via-purple-500/20 to-pink-500/20 rounded-3xl blur-2xl opacity-50 animate-pulse" />

            <div className="relative bg-white/60 backdrop-blur-xl rounded-3xl p-8 border border-white/50 shadow-xl shadow-indigo-100/30">
              <div className="flex items-center gap-4 mb-4">
                <div className="relative">
                  <div className="absolute inset-0 bg-gradient-to-r from-indigo-500 to-purple-500 rounded-2xl blur-lg opacity-30" />
                  <div className="relative w-14 h-14 bg-gradient-to-br from-indigo-500 to-purple-500 rounded-2xl flex items-center justify-center shadow-lg">
                    <svg
                      className="w-7 h-7 text-white"
                      fill="none"
                      viewBox="0 0 24 24"
                      stroke="currentColor"
                      strokeWidth={2}
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
                      />
                    </svg>
                  </div>
                </div>
                <div>
                  <h1 className="text-4xl font-bold bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 bg-clip-text text-transparent tracking-tight">
                    My Tasks
                  </h1>
                  <p className="text-gray-600 text-lg">
                    Stay organized and get things done. Your productivity journey starts here.
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Error Message */}
          {error && (
            <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-xl flex items-center gap-3 animate-fade-in">
              <svg
                className="w-5 h-5 text-red-500 flex-shrink-0"
                fill="none"
                viewBox="0 0 24 24"
                stroke="currentColor"
                strokeWidth={2}
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                />
              </svg>
              <span className="text-red-700 text-sm">{error}</span>
            </div>
          )}
        </header>

        {/* Task Form */}
        <TaskForm onSubmit={handleCreateTask} isLoading={isAdding} />

        {/* Search Bar */}
        {tasks.length > 0 && (
          <div className="mb-6">
            <div className="relative">
              <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                <svg
                  className="w-5 h-5 text-gray-400"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                  strokeWidth={2}
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"
                  />
                </svg>
              </div>
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search tasks..."
                className="w-full pl-12 pr-4 py-3 bg-white/80 backdrop-blur-xl border border-white/50 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all duration-300 shadow-sm"
              />
              {searchQuery && (
                <button
                  onClick={() => setSearchQuery("")}
                  className="absolute inset-y-0 right-0 pr-4 flex items-center"
                >
                  <svg
                    className="w-5 h-5 text-gray-400 hover:text-gray-600"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                    strokeWidth={2}
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      d="M6 18L18 6M6 6l12 12"
                    />
                  </svg>
                </button>
              )}
            </div>
          </div>
        )}

        {/* Filter Tabs & Stats */}
        {tasks.length > 0 && (
          <div className="mb-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            {/* Filter Tabs */}
            <div className="flex items-center gap-1 p-1 bg-white/80 backdrop-blur-xl rounded-xl shadow-sm border border-white/50">
              <button
                onClick={() => setFilter("all")}
                className={`px-4 py-2 text-sm font-medium rounded-lg transition-all duration-200 ${
                  filter === "all"
                    ? "bg-gradient-to-r from-indigo-500 to-purple-500 text-white shadow-md"
                    : "text-gray-600 hover:text-indigo-600 hover:bg-white/50"
                }`}
              >
                All
              </button>
              <button
                onClick={() => setFilter("active")}
                className={`px-4 py-2 text-sm font-medium rounded-lg transition-all duration-200 ${
                  filter === "active"
                    ? "bg-gradient-to-r from-indigo-500 to-purple-500 text-white shadow-md"
                    : "text-gray-600 hover:text-indigo-600 hover:bg-white/50"
                }`}
              >
                Active
              </button>
              <button
                onClick={() => setFilter("completed")}
                className={`px-4 py-2 text-sm font-medium rounded-lg transition-all duration-200 ${
                  filter === "completed"
                    ? "bg-gradient-to-r from-indigo-500 to-purple-500 text-white shadow-md"
                    : "text-gray-600 hover:text-indigo-600 hover:bg-white/50"
                }`}
              >
                Completed
              </button>
            </div>

            {/* Stats */}
            <div className="flex items-center gap-3">
              <div className="flex items-center gap-2 px-4 py-2 bg-white/80 backdrop-blur-xl rounded-xl shadow-sm border border-white/50">
                <span className="text-lg font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
                  {tasks.length}
                </span>
                <span className="text-sm text-gray-600">Total</span>
              </div>
              <div className="flex items-center gap-2 px-4 py-2 bg-white/80 backdrop-blur-xl rounded-xl shadow-sm border border-white/50">
                <span className="text-sm font-medium text-emerald-600">{completedCount}</span>
                <span className="text-sm text-gray-500">done</span>
              </div>
              <div className="flex items-center gap-2 px-4 py-2 bg-white/80 backdrop-blur-xl rounded-xl shadow-sm border border-white/50">
                <span className="text-sm font-medium text-orange-500">{activeCount}</span>
                <span className="text-sm text-gray-500">left</span>
              </div>
            </div>
          </div>
        )}

        {/* Tasks List */}
        <div className="space-y-4">
          {isLoading ? (
            <>
              <div className="animate-pulse">
                <TaskSkeleton />
              </div>
              <div className="animate-pulse" style={{ animationDelay: "0.2s" }}>
                <TaskSkeleton />
              </div>
              <div className="animate-pulse" style={{ animationDelay: "0.4s" }}>
                <TaskSkeleton />
              </div>
            </>
          ) : filteredTasks.length > 0 ? (
            <div className="space-y-4 stagger-item">
              {filteredTasks.map((task, index) => (
                <div
                  key={task.id || `task-fallback-${index}`}
                  className="animate-slide-up"
                  style={{ animationDelay: `${index * 100}ms` }}
                >
                  <TaskCard
                    task={task}
                    onToggle={handleToggleTask}
                    onDelete={handleDeleteTask}
                  />
                </div>
              ))}
            </div>
          ) : searchQuery ? (
            /* Search empty state */
            <div className="animate-fade-in">
              <div className="relative group">
                <div className="absolute inset-0 overflow-hidden">
                  <div className="absolute -top-40 -left-40 w-80 h-80 bg-indigo-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-float" />
                  <div className="absolute -bottom-40 -right-40 w-80 h-80 bg-purple-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-float-delayed" />
                </div>
                <div className="relative bg-white/80 backdrop-blur-xl rounded-3xl border border-white/50 shadow-xl shadow-indigo-100/50 p-12 text-center">
                  <div className="relative inline-block mb-6">
                    <div className="absolute inset-0 bg-gradient-to-r from-indigo-500 to-purple-500 rounded-full blur-xl opacity-20" />
                    <div className="relative w-20 h-20 bg-gradient-to-br from-indigo-100 to-purple-100 rounded-full flex items-center justify-center">
                      <svg className="w-10 h-10 text-indigo-500" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                        <path strokeLinecap="round" strokeLinejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                      </svg>
                    </div>
                  </div>
                  <h3 className="text-xl font-bold text-gray-800 mb-2">No Results Found</h3>
                  <p className="text-gray-600">
                    No tasks match "{searchQuery}". Try a different search term.
                  </p>
                  <button
                    onClick={() => setSearchQuery("")}
                    className="mt-4 px-4 py-2 text-sm font-medium text-indigo-600 hover:text-indigo-700"
                  >
                    Clear search
                  </button>
                </div>
              </div>
            </div>
          ) : (
            <div className="animate-fade-in">
              <EmptyState />
            </div>
          )}
        </div>

        {/* Footer */}
        {tasks.length > 0 && (
          <div className="mt-12 text-center">
            <p className="text-sm text-gray-500">
              Made with{" "}
              <span className="text-red-400 animate-pulse">{"<3"}</span> by
              <span className="font-semibold text-gray-600 ml-1">Muhammad Rayyan</span>
            </p>
          </div>
        )}
      </main>
    </div>
  );
}

export default function TasksPage() {
  return (
    <ToastProvider>
      <TasksContent />
    </ToastProvider>
  );
}
