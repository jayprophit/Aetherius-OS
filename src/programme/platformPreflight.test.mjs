import { describe, expect, it } from "vitest";
import { classifyPlatformReadiness } from "../../scripts/platform-readiness.mjs";

const ok = status => ({status});
const complete = () => ({
  desktop: {node:ok("AVAILABLE"), cargo:ok("AVAILABLE"), rustc:ok("AVAILABLE"),
    tauriConfig:ok("PRESENT"), cargoManifest:ok("PRESENT")},
  android: {javaHome:ok("SET"), androidHome:ok("SET"), androidSdkRoot:ok("MISSING"),
    ndkHome:ok("SET"), androidNdkHome:ok("MISSING"), adb:ok("AVAILABLE"), generatedProject:ok("PRESENT")},
  ios: {availableOnThisHost:true, xcodebuild:ok("AVAILABLE"), generatedProject:ok("PRESENT")},
  vm: {docker:ok("AVAILABLE"), compose:ok("AVAILABLE"), dockerfile:ok("PRESENT"), composeFile:ok("PRESENT")},
  web: {dist:ok("PRESENT"), pwaManifest:ok("PRESENT"), serviceWorkerSource:ok("PRESENT")},
});
describe("platform preflight prerequisite classification", () => {
  it("reports prerequisite readiness on complete synthetic checks", () => {
    for(const platform of Object.values(classifyPlatformReadiness(complete()))) {
      expect(platform.status).toBe("BUILDABLE");
      expect(platform.blockedBy).toEqual([]);
    }
  });
  it("blocks Android if project or NDK is missing despite Java and adb", () => {
    const checks=complete();
    checks.android.ndkHome=ok("MISSING");
    checks.android.generatedProject=ok("MISSING");
    expect(classifyPlatformReadiness(checks).android).toMatchObject({
      status:"BLOCKED", blockedBy:["generatedProject","ndkHome|androidNdkHome"]
    });
    checks.android.androidNdkHome=ok("SET");
    checks.android.generatedProject=ok("PRESENT");
    expect(classifyPlatformReadiness(checks).android.status).toBe("BUILDABLE");
  });
  it("blocks iOS without host or generated project, despite Xcode", () => {
    const checks=complete();
    checks.ios.availableOnThisHost=false;
    checks.ios.generatedProject=ok("MISSING");
    expect(classifyPlatformReadiness(checks).ios).toMatchObject({
      status:"BLOCKED", blockedBy:["macOS","generatedProject"]
    });
  });
  it("blocks VM if recipe files are absent despite Docker tools", () => {
    const checks=complete();
    checks.vm.dockerfile=ok("MISSING");
    checks.vm.composeFile=ok("MISSING");
    expect(classifyPlatformReadiness(checks).vm).toMatchObject({
      status:"BLOCKED", blockedBy:["dockerfile","composeFile"]
    });
  });
  it("does not infer web readiness from dist/index.html alone", () => {
    const checks=complete();
    checks.web.pwaManifest=ok("MISSING");
    checks.web.serviceWorkerSource=ok("MISSING");
    expect(classifyPlatformReadiness(checks).web).toMatchObject({
      status:"UNVERIFIED", blockedBy:["pwaManifest","serviceWorkerSource"]
    });
  });
  it("fails closed when a required check is absent or unexpectedly labelled", () => {
    const checks=complete();
    delete checks.desktop.node;
    checks.desktop.rustc=ok("UNKNOWN");
    expect(classifyPlatformReadiness(checks).desktop).toMatchObject({
      status:"BLOCKED", blockedBy:["node","rustc"]
    });
  });
});
