export type Priority = "low" | "medium" | "high";

export interface Subtask {
  id: number;
  task_id: number;
  title: string;
  is_completed: boolean;
}

export interface Task {
  id: number;
  title: string;
  description: string;
  priority: Priority;
  category: string | null;
  deadline: string | null;
  is_completed: boolean;
  created_at: string;
  updated_at: string;
  subtasks: Subtask[];
}

export interface TaskFormData {
  title: string;
  description?: string;
  priority: Priority;
  category?: string;
  deadline?: string;
}
