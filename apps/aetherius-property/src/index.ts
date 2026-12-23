export interface Actor { id: string; roles: string[]; }
export interface Property { id: string; landlordId: string; title: string; rent: number; rooms: number; available: boolean; tenantId: string | null; }
export interface Application { id: string; propertyId: string; tenantId: string; status: "submitted" | "approved" | "rejected"; }
export interface MaintenanceRequest { id: string; propertyId: string; tenantId: string; description: string; status: "open" | "scheduled" | "done"; }
export interface ConstructionProject { id: string; ownerId: string; name: string; tasks: { id: string; title: string; done: boolean; cost: number }[]; }

export class PropertyService {
  private seq = 0;
  properties = new Map<string, Property>();
  applications = new Map<string, Application>();
  maintenance = new Map<string, MaintenanceRequest>();
  projects = new Map<string, ConstructionProject>();
  addProperty(landlord: Actor, input: { title: string; rent: number; rooms: number }): Property {
    if (!landlord.roles.includes("landlord")) throw new Error("requires landlord role");
    if (!input.title || input.rent < 0 || input.rooms < 1) throw new Error("invalid property");
    const p: Property = { id: `prop-${++this.seq}`, landlordId: landlord.id, title: input.title, rent: input.rent, rooms: input.rooms, available: true, tenantId: null };
    this.properties.set(p.id, p); return p;
  }
  search(maxRent: number, minRooms = 1): Property[] {
    return [...this.properties.values()].filter((p) => p.available && p.rent <= maxRent && p.rooms >= minRooms);
  }
  apply(tenant: Actor, propertyId: string): Application {
    const p = this.properties.get(propertyId); if (!p || !p.available) throw new Error("property unavailable");
    if (tenant.id === p.landlordId) throw new Error("landlord cannot apply");
    const a: Application = { id: `app-${++this.seq}`, propertyId, tenantId: tenant.id, status: "submitted" };
    this.applications.set(a.id, a); return a;
  }
  decide(landlord: Actor, appId: string, approve: boolean): Application {
    const a = this.applications.get(appId); if (!a) throw new Error("application not found");
    const p = this.properties.get(a.propertyId); if (!p || p.landlordId !== landlord.id) throw new Error("not landlord");
    if (a.status !== "submitted") throw new Error("already decided");
    a.status = approve ? "approved" : "rejected";
    if (approve) { p.available = false; p.tenantId = a.tenantId; }
    return a;
  }
  requestMaintenance(tenant: Actor, propertyId: string, description: string): MaintenanceRequest {
    const p = this.properties.get(propertyId); if (!p || p.tenantId !== tenant.id) throw new Error("not tenant of property");
    if (!description.trim()) throw new Error("description required");
    const m: MaintenanceRequest = { id: `mnt-${++this.seq}`, propertyId, tenantId: tenant.id, description, status: "open" };
    this.maintenance.set(m.id, m); return m;
  }
  resolveMaintenance(landlord: Actor, id: string): MaintenanceRequest {
    const m = this.maintenance.get(id); if (!m) throw new Error("request not found");
    const p = this.properties.get(m.propertyId); if (!p || p.landlordId !== landlord.id) throw new Error("not landlord");
    m.status = "done"; return m;
  }
  createProject(owner: Actor, name: string): ConstructionProject {
    if (!owner.roles.includes("builder")) throw new Error("requires builder role");
    const p: ConstructionProject = { id: `cproj-${++this.seq}`, ownerId: owner.id, name, tasks: [] };
    this.projects.set(p.id, p); return p;
  }
  addTask(owner: Actor, projectId: string, title: string, cost: number): ConstructionProject {
    const p = this.projects.get(projectId); if (!p || p.ownerId !== owner.id) throw new Error("project not owned");
    p.tasks.push({ id: `task-${++this.seq}`, title, done: false, cost }); return p;
  }
  completeTask(owner: Actor, projectId: string, taskId: string): number {
    const p = this.projects.get(projectId); if (!p || p.ownerId !== owner.id) throw new Error("project not owned");
    const t = p.tasks.find((x) => x.id === taskId); if (!t) throw new Error("task not found");
    t.done = true; return p.tasks.filter((x) => x.done).reduce((n, x) => n + x.cost, 0);
  }
}
