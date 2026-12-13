"use client";

import { Priority, Task } from "@/types/task";

interface TaskItemProps {
  task: Task;
  onToggleComplete: (id: number) => void;
  onEdit: (task: Task) => void;
  onDelete: (id: number) => void;
}

const PRIORITY_STYLES: Record<Priority, string> = {
  low: "bg-emerald-100 text-emerald-800",
  medium: "bg-amber-100 text-amber-800",
  high: "bg-rose-100 text-rose-800",
};

export default function TaskItem({
  task,
  onToggleComplete,
  onEdit,
  onDelete,
}: TaskItemProps) {
  return (
    <div
      className={`flex items-start justify-between gap-4 rounded-xl border p-4 transition ${
        task.is_completed
          ? "border-slate-200 bg-slate-50 opacity-75"
          : "border-slate-200 bg-white shadow-sm"
      }`}
    >
      <div className="flex items-start gap-3">
        <input
          type="checkbox"
          checked={task.is_completed}
          onChange={() => onToggleComplete(task.id)}
          aria-label={`Mark ${task.title} as completed`}
          className="mt-1 h-4 w-4 cursor-pointer rounded border-slate-300 text-blue-600"
        />
        <div>
          <h3
            className={`font-medium ${
              task.is_completed
                ? "text-slate-500 line-through"
                : "text-slate-900"
            }`}
          >
            {task.title}
          </h3>

          {task.description && (
            <p className="mt-1 text-sm text-slate-600">{task.description}</p>
          )}

          {task.subtasks && task.subtasks.length > 0 && (
            <ul className="mt-2 list-disc space-y-1 pl-5 text-xs text-slate-600">
              {task.subtasks.map((sub) => (
                <li key={sub.id}>{sub.title}</li>
              ))}
            </ul>
          )}

          <div className="mt-2 flex flex-wrap items-center gap-2 text-xs">
            <span
              className={`rounded-full px-2.5 py-0.5 font-medium capitalize ${
                PRIORITY_STYLES[task.priority]
              }`}
            >
              {task.priority}
            </span>

            {task.category && (
              <span className="rounded-full bg-slate-100 px-2.5 py-0.5 font-medium text-slate-700">
                {task.category}
              </span>
            )}

            {task.deadline && (
              <span className="text-slate-500">
                Due: {new Date(task.deadline).toLocaleString()}
              </span>
            )}
          </div>
        </div>
      </div>

      <div className="flex shrink-0 items-center gap-2">
        <button
          type="button"
          onClick={() => onEdit(task)}
          className="rounded-md px-2.5 py-1 text-xs font-medium text-slate-600 hover:bg-slate-100"
        >
          Edit
        </button>
        <button
          type="button"
          onClick={() => onDelete(task.id)}
          className="rounded-md px-2.5 py-1 text-xs font-medium text-rose-600 hover:bg-rose-50"
        >
          Delete
        </button>
      </div>
    </div>
  );
}
