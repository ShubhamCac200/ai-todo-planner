import { Task, TaskFormData } from "@/types/task";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000";

async function handleResponse<T>(response: Response): Promise<T> {
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    const message =
      data.message || data.error || `Request failed with status ${response.status}`;
    throw new Error(message);
  }
  return data as T;
}

export async function fetchTasks(filter?: {
  priority?: string;
  completed?: string;
}): Promise<Task[]> {
  const params = new URLSearchParams();
  if (filter?.priority) params.set("priority", filter.priority);
  if (filter?.completed) params.set("completed", filter.completed);

  const queryString = params.toString();
  const url = `${API_BASE_URL}/api/tasks${queryString ? `?${queryString}` : ""}`;

  const response = await fetch(url, { cache: "no-store" });
  const data = await handleResponse<{ tasks: Task[] }>(response);
  return data.tasks;
}

export async function createTask(payload: TaskFormData): Promise<Task> {
  const response = await fetch(`${API_BASE_URL}/api/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await handleResponse<{ task: Task }>(response);
  return data.task;
}

export async function updateTask(
  id: number,
  payload: Partial<TaskFormData> & { is_completed?: boolean }
): Promise<Task> {
  const response = await fetch(`${API_BASE_URL}/api/tasks/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await handleResponse<{ task: Task }>(response);
  return data.task;
}

export async function deleteTask(id: number): Promise<void> {
  const response = await fetch(`${API_BASE_URL}/api/tasks/${id}`, {
    method: "DELETE",
  });
  await handleResponse<{ message: string }>(response);
}

export async function toggleTaskComplete(id: number): Promise<Task> {
  const response = await fetch(`${API_BASE_URL}/api/tasks/${id}/complete`, {
    method: "PATCH",
  });
  const data = await handleResponse<{ task: Task }>(response);
  return data.task;
}

export async function addSubtasks(id: number, subtasks: string[]): Promise<Task> {
  const response = await fetch(`${API_BASE_URL}/api/tasks/${id}/subtasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ subtasks }),
  });
  const data = await handleResponse<{ task: Task }>(response);
  return data.task;
}

export async function aiSuggestPriority(title: string, description = "") {
  const response = await fetch(`${API_BASE_URL}/api/ai/suggest-priority`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, description }),
  });
  return handleResponse<{ priority: "low" | "medium" | "high"; reason: string }>(response);
}

export async function aiCategorize(title: string, description = "") {
  const response = await fetch(`${API_BASE_URL}/api/ai/categorize`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, description }),
  });
  return handleResponse<{ category: string; reason: string }>(response);
}

export async function aiBreakdown(title: string, description = "") {
  const response = await fetch(`${API_BASE_URL}/api/ai/breakdown`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, description }),
  });
  return handleResponse<{ subtasks: string[] }>(response);
}

export interface ScheduleBlock {
  time_block: string;
  task_id: number;
  title: string;
  reason: string;
}

export async function aiDailySchedule() {
  const response = await fetch(`${API_BASE_URL}/api/ai/daily-schedule`, {
    method: "POST",
  });
  return handleResponse<{ summary: string; schedule: ScheduleBlock[] }>(response);
}
