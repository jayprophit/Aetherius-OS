import { ATHLETICS_DRILLS, ATHLETICS_SAFETY, HURDLES_TRACKING_FIELDS, THROWS_TRACKING_FIELDS, ADDITIONAL_AUDIO, type AthleticsDrill } from "./data.ts";

export interface PracticeLog {
  drillId: number;
  athleteId: string;
  rpe: number;
  pain: number;
  notes: string;
  completed: boolean;
}

export interface SessionPlan {
  event: string;
  title: string;
  drills: AthleticsDrill[];
  safety: string[];
  trackingFields: string[];
  stopIfPainAtLeast: number;
}

export class AthleticsCoach {
  static SIMULATION_OR_LOCAL_ONLY = true;
  private logs: PracticeLog[] = [];

  library(): AthleticsDrill[] { return ATHLETICS_DRILLS.map((d) => ({ ...d, cues: [...d.cues] })); }

  drill(id: number): AthleticsDrill {
    const found = ATHLETICS_DRILLS.find((d) => d.id === id);
    if (!found) throw new Error("drill not found");
    return { ...found, cues: [...found.cues] };
  }

  search(query: string): AthleticsDrill[] {
    const q = query.trim().toLowerCase();
    if (!q) throw new Error("query required");
    return ATHLETICS_DRILLS.filter((d) => d.title.toLowerCase().includes(q) || d.event.includes(q) || d.cues.some((c) => c.toLowerCase().includes(q))).map((d) => ({ ...d, cues: [...d.cues] }));
  }

  byDiscipline(discipline: "throws" | "hurdles"): AthleticsDrill[] {
    if (discipline !== "throws" && discipline !== "hurdles") throw new Error("unknown discipline");
    return ATHLETICS_DRILLS.filter((d) => d.discipline === discipline).map((d) => ({ ...d, cues: [...d.cues] }));
  }

  plan(event: string, maxDrills = 4): SessionPlan {
    if (!event.trim() || !Number.isInteger(maxDrills) || maxDrills < 1 || maxDrills > 10) throw new Error("invalid plan options");
    const drills = ATHLETICS_DRILLS.filter((d) => d.event === event).slice(0, maxDrills);
    if (drills.length === 0) {
      const safe = event === "shot_put" || event === "discus" || event === "javelin" || event === "hammer" ? "Olympic throws require suitable facilities and qualified supervision." : "Use suitable facilities and qualified supervision.";
      return { event, title: `No matching drills for ${event}`, drills: [], safety: [safe, ...ATHLETICS_SAFETY.slice(4)], trackingFields: HURDLES_TRACKING_FIELDS, stopIfPainAtLeast: 4 };
    }
    const fields = drills[0].discipline === "throws" ? THROWS_TRACKING_FIELDS : HURDLES_TRACKING_FIELDS;
    return { event, title: `Athena athletics session — ${event}`, drills, safety: [...ATHLETICS_SAFETY], trackingFields: [...fields], stopIfPainAtLeast: 4 };
  }

  logPractice(input: PracticeLog): { log: PracticeLog; stopRecommended: boolean; reasons: string[] } {
    if (!input.athleteId.trim()) throw new Error("athleteId required");
    this.drill(input.drillId);
    if (!Number.isFinite(input.rpe) || input.rpe < 0 || input.rpe > 10) throw new Error("RPE must be 0..10");
    if (!Number.isFinite(input.pain) || input.pain < 0 || input.pain > 10) throw new Error("pain must be 0..10");
    const log: PracticeLog = { drillId: input.drillId, athleteId: input.athleteId, rpe: input.rpe, pain: input.pain, notes: String(input.notes || ""), completed: Boolean(input.completed) };
    this.logs.push(log);
    const reasons: string[] = [];
    if (log.pain >= 4) reasons.push("pain threshold reached — stop and seek qualified advice if persistent or sharp");
    if (log.rpe >= 9) reasons.push("very high effort — reduce load and prioritise recovery");
    return { log: { ...log }, stopRecommended: reasons.length > 0, reasons };
  }

  history(athleteId: string): PracticeLog[] {
    if (!athleteId.trim()) throw new Error("athleteId required");
    return this.logs.filter((l) => l.athleteId === athleteId).map((l) => ({ ...l }));
  }

  additionalAudio(): typeof ADDITIONAL_AUDIO { return ADDITIONAL_AUDIO.map((a) => ({ ...a })); }

  safetyNotes(): string[] { return [...ATHLETICS_SAFETY]; }
}

export { ATHLETICS_DRILLS, ATHLETICS_SAFETY, THROWS_TRACKING_FIELDS, HURDLES_TRACKING_FIELDS, ADDITIONAL_AUDIO };
