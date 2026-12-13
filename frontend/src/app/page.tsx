"use client";

import { useEffect, useState } from "react";
import AiAssistantPanel from "@/components/AiAssistantPanel";
import TaskForm from "@/components/TaskForm";
import TaskList from "@/components/TaskList";
import {
  addSubtasks,
  createTask,
  deleteTask,
  fetchTasks,
  toggleTaskComplete,
  updateTask,
} from "@/lib/api";
import { Priority, Task, TaskFormData } from "@/types/task";

type FilterMode = "all" | "pending" | "completed";

export default function HomePage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [filter, setFilter] = useState<FilterMode>("all");
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function loadTasks() {
    setIsLoading(true);
    setError(null);
    try {
      const data = await fetchTasks();
      setTasks(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load tasks.");
    } finally {
      setIsLoading(false);
    }
  }

  useEffect(() => {
    loadTasks();
  }, []);

  async function handleFormSubmit(formData: TaskFormData) {
    setIsSubmitting(true);
    setError(null);
    try {
      if (editingTask) {
        const updated = await updateTask(editingTask.id, formData);
        setTasks((prev) =>
          prev.map((t) => (t.id === updated.id ? updated : t))
        );
        setEditingTask(null);
      } else {
        const created = await createTask(formData);
        setTasks((prev) => [created, ...prev]);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to save task.");
    } finally {
      setIsSubmitting(false);
    }
  }

  async function handleToggleComplete(id: number) {
    setError(null);
    try {
      const updated = await toggleTaskComplete(id);
      setTasks((prev) => prev.map((t) => (t.id === updated.id ? updated : t)));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to update task.");
    }
  }

  async function handleDelete(id: number) {
    setError(null);
    try {
      await deleteTask(id);
      setTasks((prev) => prev.filter((t) => t.id !== id));
      if (editingTask?.id === id) setEditingTask(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to delete task.");
    }
  }

  const completedCount = tasks.filter((t) => t.is_completed).length;
  const filteredTasks = tasks.filter((t) => {
    if (filter === "pending") return !t.is_completed;
    if (filter === "completed") return t.is_completed;
    return true;
  });

  return (
    <main className="min-h-screen bg-slate-100 py-8 px-4">
      <div className="mx-auto max-w-3xl space-y-6">
        <header className="flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold text-slate-900">
              AI Todo &amp; Daily Planner
            </h1>
            <p className="text-sm text-slate-600">
              {tasks.length} total &middot; {completedCount} completed &middot;{" "}
              {tasks.length - completedCount} pending
            </p>
          </div>
          <div className="flex gap-1 rounded-lg bg-white p-1 shadow-sm">
            {(["all", "pending", "completed"] as FilterMode[]).map((mode) => (
              <button
                key={mode}
                type="button"
                onClick={() => setFilter(mode)}
                className={`rounded-md px-3 py-1 text-xs font-medium capitalize transition ${
                  filter === mode
                    ? "bg-blue-600 text-white"
                    : "text-slate-600 hover:bg-slate-100"
                }`}
              >
                {mode}
              </button>
            ))}
          </div>
        </header>

        {error && (
          <div className="rounded-lg border border-rose-200 bg-rose-50 px-4 py-3 text-sm text-rose-700">
            {error}
          </div>
        )}

        <TaskForm
          editingTask={editingTask}
          onSubmit={handleFormSubmit}
          onCancelEdit={() => setEditingTask(null)}
          isSubmitting={isSubmitting}
        />

        <AiAssistantPanel
          tasks={tasks}
          onApplyPriorityAndCategory={async (
            taskId: number,
            updates: { priority?: Priority; category?: string }
          ) => {
            const updated = await updateTask(taskId, updates);
            setTasks((prev) =>
              prev.map((t) => (t.id === updated.id ? updated : t))
            );
          }}
          onSaveSubtasks={async (taskId: number, subtasks: string[]) => {
            const updated = await addSubtasks(taskId, subtasks);
            setTasks((prev) =>
              prev.map((t) => (t.id === updated.id ? updated : t))
            );
          }}
        />

        {isLoading ? (
          <div className="rounded-xl border border-slate-200 bg-white p-8 text-center text-sm text-slate-500">
            Loading tasks...
          </div>
        ) : (
          <TaskList
            tasks={filteredTasks}
            onToggleComplete={handleToggleComplete}
            onEdit={setEditingTask}
            onDelete={handleDelete}
          />
        )}
      </div>
    </main>
  );
}
