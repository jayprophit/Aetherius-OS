export interface Actor { id: string; roles: string[]; }
export interface Job { id: string; employerId: string; title: string; company: string; skills: string[]; salaryMin: number; salaryMax: number; remote: boolean; status: "open" | "closed"; }
export interface Application { id: string; jobId: string; candidateId: string; skills: string[]; matchPercent: number; status: "applied" | "screening" | "interview" | "offer" | "hired" | "rejected"; interviewSlot: string | null; }

function requireRole(actor: Actor, role: string): void {
  if (!actor.roles.includes(role)) throw new Error(`requires role ${role}`);
}
function match(jobSkills: string[], candidateSkills: string[]): number {
  const a = new Set(jobSkills.map((s) => s.toLowerCase()));
  const b = new Set(candidateSkills.map((s) => s.toLowerCase()));
  const union = new Set([...a, ...b]);
  if (union.size === 0) return 0;
  let hit = 0;
  for (const s of a) if (b.has(s)) hit++;
  return Math.round((hit / union.size) * 100);
}

export class JobService {
  private seq = 0;
  jobs = new Map<string, Job>();
  applications = new Map<string, Application>();
  createJob(employer: Actor, input: { title: string; company: string; skills: string[]; salaryMin: number; salaryMax: number; remote?: boolean }): Job {
    requireRole(employer, "employer");
    if (!input.title || input.salaryMin < 0 || input.salaryMax < input.salaryMin) throw new Error("invalid job");
    const job: Job = { id: `job-${++this.seq}`, employerId: employer.id, title: input.title, company: input.company, skills: [...new Set(input.skills.map((s) => s.toLowerCase()))], salaryMin: input.salaryMin, salaryMax: input.salaryMax, remote: Boolean(input.remote), status: "open" };
    this.jobs.set(job.id, job); return job;
  }
  closeJob(employer: Actor, jobId: string): Job {
    const job = this.jobs.get(jobId); if (!job) throw new Error("job not found");
    if (job.employerId !== employer.id) throw new Error("not job owner");
    job.status = "closed"; return job;
  }
  apply(candidate: Actor, jobId: string, skills: string[]): Application {
    const job = this.jobs.get(jobId); if (!job || job.status !== "open") throw new Error("job unavailable");
    for (const app of this.applications.values()) if (app.jobId === jobId && app.candidateId === candidate.id) throw new Error("duplicate application");
    const app: Application = { id: `app-${++this.seq}`, jobId, candidateId: candidate.id, skills: [...new Set(skills.map((s) => s.toLowerCase()))], matchPercent: match(job.skills, skills), status: "applied", interviewSlot: null };
    this.applications.set(app.id, app); return app;
  }
  updateStatus(employer: Actor, appId: string, status: Application["status"]): Application {
    const app = this.applications.get(appId); if (!app) throw new Error("application not found");
    const job = this.jobs.get(app.jobId); if (!job || job.employerId !== employer.id) throw new Error("not job owner");
    app.status = status; return app;
  }
  scheduleInterview(employer: Actor, appId: string, slot: string): Application {
    const app = this.applications.get(appId); if (!app) throw new Error("application not found");
    const job = this.jobs.get(app.jobId); if (!job || job.employerId !== employer.id) throw new Error("not job owner");
    if (app.status === "rejected" || app.status === "hired") throw new Error("closed application");
    if (!slot) throw new Error("slot required");
    app.status = "interview"; app.interviewSlot = slot; return app;
  }
  search(query: string, opts: { remote?: boolean; minSalary?: number } = {}): Job[] {
    const q = query.trim().toLowerCase();
    return [...this.jobs.values()].filter((j) => j.status === "open"
      && (opts.remote === undefined || j.remote === opts.remote)
      && (opts.minSalary === undefined || j.salaryMax >= opts.minSalary)
      && (!q || (j.title + " " + j.company + " " + j.skills.join(" ")).toLowerCase().includes(q)));
  }
}
