"use client";

import { useState } from "react";
import {
  ScheduleBlock,
  aiBreakdown,
  aiCategorize,
  aiDailySchedule,
  aiSuggestPriority,
} from "@/lib/api";
import { Priority, Task } from "@/types/task";

interface AiAssistantPanelProps {
  tasks: Task[];
  onApplyPriorityAndCategory: (
    taskId: number,
    updates: { priority?: Priority; category?: string }
  ) => Promise<void>;
  onSaveSubtasks: (taskId: number, subtasks: string[]) => Promise<void>;
}

export default function AiAssistantPanel({
  tasks,
  onApplyPriorityAndCategory,
  onSaveSubtasks,
}: AiAssistantPanelProps) {
  const [selectedTaskId, setSelectedTaskId] = useState<number | "">("");
  const [loadingAction, setLoadingAction] = useState<string | null>(null);
  const [aiError, setAiError] = useState<string | null>(null);

  const [prioritySuggestion, setPrioritySuggestion] = useState<{
    taskId: number;
    priority: Priority;
    reason: string;
  } | null>(null);

  const [categorySuggestion, setCategorySuggestion] = useState<{
    taskId: number;
    category: string;
    reason: string;
  } | null>(null);

  const [subtaskSuggestion, setSubtaskSuggestion] = useState<{
    taskId: number;
    subtasks: string[];
  } | null>(null);

  const [dailyPlan, setDailyPlan] = useState<{
    summary: string;
    schedule: ScheduleBlock[];
  } | null>(null);

  const selectedTask = tasks.find((t) => t.id === selectedTaskId) || null;

  async function handleSuggestPriority() {
    if (!selectedTask) return;
    setLoadingAction("priority");
    setAiError(null);
    try {
      const res = await aiSuggestPriority(selectedTask.title, selectedTask.description);
      setPrioritySuggestion({ taskId: selectedTask.id, ...res });
    } catch (err) {
      setAiError(err instanceof Error ? err.message : "AI request failed.");
    } finally {
      setLoadingAction(null);
    }
  }

  async function handleSuggestCategory() {
    if (!selectedTask) return;
    setLoadingAction("category");
    setAiError(null);
    try {
      const res = await aiCategorize(selectedTask.title, selectedTask.description);
      setCategorySuggestion({ taskId: selectedTask.id, ...res });
    } catch (err) {
      setAiError(err instanceof Error ? err.message : "AI request failed.");
    } finally {
      setLoadingAction(null);
    }
  }

  async function handleBreakdown() {
    if (!selectedTask) return;
    setLoadingAction("breakdown");
    setAiError(null);
    try {
      const res = await aiBreakdown(selectedTask.title, selectedTask.description);
      setSubtaskSuggestion({ taskId: selectedTask.id, subtasks: res.subtasks });
    } catch (err) {
      setAiError(err instanceof Error ? err.message : "AI request failed.");
    } finally {
      setLoadingAction(null);
    }
  }

  async function handleGenerateSchedule() {
    setLoadingAction("schedule");
    setAiError(null);
    try {
      const res = await aiDailySchedule();
      setDailyPlan(res);
    } catch (err) {
      setAiError(err instanceof Error ? err.message : "AI request failed.");
    } finally {
      setLoadingAction(null);
    }
  }

  return (
    <section className="rounded-xl border border-indigo-200 bg-indigo-50/50 p-5 shadow-sm">
      <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="text-lg font-semibold text-indigo-950">
            AI Planner Assistant
          </h2>
          <p className="text-xs text-indigo-700">
            AI suggests; you review and approve before anything is saved.
          </p>
        </div>
        <button
          type="button"
          onClick={handleGenerateSchedule}
          disabled={loadingAction !== null}
          className="rounded-lg bg-indigo-600 px-3 py-1.5 text-xs font-medium text-white hover:bg-indigo-700 disabled:opacity-50"
        >
          {loadingAction === "schedule" ? "Planning..." : "Generate Daily Schedule"}
        </button>
      </div>

      {aiError && (
        <div className="mb-3 rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 text-xs text-rose-700">
          {aiError}
        </div>
      )}

      <div className="flex flex-col gap-2 sm:flex-row sm:items-center">
        <select
          value={selectedTaskId}
          onChange={(e) =>
            setSelectedTaskId(e.target.value ? Number(e.target.value) : "")
          }
          className="flex-1 rounded-lg border border-indigo-200 bg-white px-3 py-2 text-sm text-slate-800"
        >
          <option value="">Select a task for AI assistance...</option>
          {tasks.map((t) => (
            <option key={t.id} value={t.id}>
              {t.title} ({t.priority})
            </option>
          ))}
        </select>

        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            disabled={!selectedTask || loadingAction !== null}
            onClick={handleSuggestPriority}
            className="rounded-lg border border-indigo-300 bg-white px-3 py-2 text-xs font-medium text-indigo-700 hover:bg-indigo-50 disabled:opacity-50"
          >
            {loadingAction === "priority" ? "..." : "Suggest Priority"}
          </button>
          <button
            type="button"
            disabled={!selectedTask || loadingAction !== null}
            onClick={handleSuggestCategory}
            className="rounded-lg border border-indigo-300 bg-white px-3 py-2 text-xs font-medium text-indigo-700 hover:bg-indigo-50 disabled:opacity-50"
          >
            {loadingAction === "category" ? "..." : "Categorize"}
          </button>
          <button
            type="button"
            disabled={!selectedTask || loadingAction !== null}
            onClick={handleBreakdown}
            className="rounded-lg border border-indigo-300 bg-white px-3 py-2 text-xs font-medium text-indigo-700 hover:bg-indigo-50 disabled:opacity-50"
          >
            {loadingAction === "breakdown" ? "..." : "Break Down"}
          </button>
        </div>
      </div>

      {prioritySuggestion && (
          <div className="mt-3 flex items-center justify-between gap-3 rounded-lg border border-indigo-200 bg-white p-3 text-xs text-slate-800">
            <div>
              <span className="font-semibold">Suggested Priority:</span>{" "}
              <span className="uppercase">{prioritySuggestion.priority}</span> —{" "}
              {prioritySuggestion.reason}
            </div>
            <div className="flex gap-2">
              <button
                type="button"
                onClick={async () => {
                  await onApplyPriorityAndCategory(prioritySuggestion.taskId, {
                    priority: prioritySuggestion.priority,
                  });
                  setPrioritySuggestion(null);
                }}
                className="rounded bg-indigo-600 px-2.5 py-1 font-medium text-white"
              >
                Approve
              </button>
              <button
                type="button"
                onClick={() => setPrioritySuggestion(null)}
                className="text-slate-500"
              >
                Dismiss
              </button>
            </div>
          </div>
      )}

          {categorySuggestion && (
              <div className="mt-3 flex items-center justify-between gap-3 rounded-lg border border-indigo-200 bg-white p-3 text-xs text-slate-800">
                <div>
                  <span className="font-semibold">Suggested Category:</span>{" "}
                  {categorySuggestion.category} — {categorySuggestion.reason}
                </div>
                <div className="flex gap-2">
                  <button
                    type="button"
                    onClick={async () => {
                      await onApplyPriorityAndCategory(categorySuggestion.taskId, {
                        category: categorySuggestion.category,
                      });
                      setCategorySuggestion(null);
                    }}
                    className="rounded bg-indigo-600 px-2.5 py-1 font-medium text-white"
                  >
                    Approve
                  </button>
                  <button
                    type="button"
                    onClick={() => setCategorySuggestion(null)}
                    className="text-slate-500"
                  >
                    Dismiss
                  </button>
                </div>
              </div>
      )}

              {subtaskSuggestion && (
                  <div className="mt-3 rounded-lg border border-indigo-200 bg-white p-3 text-xs text-slate-800">
                    <p className="mb-2 font-semibold">Suggested Subtasks:</p>
                    <ul className="mb-2 list-disc space-y-1 pl-5 text-slate-700">
                      {subtaskSuggestion.subtasks.map((s, i) => (
                        <li key={i}>{s}</li>
                      ))}
                    </ul>
                    <div className="flex gap-2">
                      <button
                        type="button"
                        onClick={async () => {
                          await onSaveSubtasks(
                            subtaskSuggestion.taskId,
                            subtaskSuggestion.subtasks
                          );
                          setSubtaskSuggestion(null);
                        }}
                        className="rounded bg-indigo-600 px-2.5 py-1 font-medium text-white"
                      >
                        Approve &amp; Save Subtasks
                      </button>
                      <button
                        type="button"
                        onClick={() => setSubtaskSuggestion(null)}
                        className="text-slate-500"
                      >
                        Dismiss
                      </button>
                    </div>
                  </div>
      )}

                  {dailyPlan && (
                    <div className="mt-3 rounded-lg border border-indigo-200 bg-white p-3 text-xs">
                      <div className="mb-2 flex items-center justify-between">
                        <p className="font-semibold text-indigo-950">{dailyPlan.summary}</p>
                        <button
                          type="button"
                          onClick={() => setDailyPlan(null)}
                          className="text-slate-500"
                        >
                          Close
                        </button>
                      </div>
                      <div className="space-y-1.5">
                        {dailyPlan.schedule.map((block, idx) => (
                          <div
                            key={idx}
                            className="flex flex-col rounded bg-slate-50 p-2 sm:flex-row sm:items-center sm:justify-between"
                          >
                            <span className="font-medium text-indigo-700">
                              {block.time_block} — {block.title}
                            </span>
                            <span className="text-slate-600">{block.reason}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </section>
              );
}
