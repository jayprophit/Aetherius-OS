/** Platform build-tool preflight classification. This is not a build proof. */
export function classifyPlatformReadiness(checks) {
  const missing = (group, requirements) => requirements.filter(([key, status]) =>
    group?.[key]?.status !== status).map(([key]) => key);
  const result = (group, blockedBy, fallback = "BLOCKED") => ({
    status: blockedBy.length === 0 ? "BUILDABLE" : fallback,
    blockedBy, checks: group,
  });
  const desktop = missing(checks.desktop, [
    ["node", "AVAILABLE"], ["cargo", "AVAILABLE"], ["rustc", "AVAILABLE"],
    ["tauriConfig", "PRESENT"], ["cargoManifest", "PRESENT"],
  ]);
  const android = missing(checks.android, [
    ["javaHome", "SET"], ["adb", "AVAILABLE"], ["generatedProject", "PRESENT"],
  ]);
  if (checks.android?.androidHome?.status !== "SET" && checks.android?.androidSdkRoot?.status !== "SET") {
    android.push("androidHome|androidSdkRoot");
  }
  if (checks.android?.ndkHome?.status !== "SET" && checks.android?.androidNdkHome?.status !== "SET") {
    android.push("ndkHome|androidNdkHome");
  }
  const ios = missing(checks.ios, [["xcodebuild", "AVAILABLE"], ["generatedProject", "PRESENT"]]);
  if (checks.ios?.availableOnThisHost !== true) ios.unshift("macOS");
  const vm = missing(checks.vm, [
    ["docker", "AVAILABLE"], ["compose", "AVAILABLE"], ["dockerfile", "PRESENT"], ["composeFile", "PRESENT"],
  ]);
  const web = missing(checks.web, [
    ["dist", "PRESENT"], ["pwaManifest", "PRESENT"], ["serviceWorkerSource", "PRESENT"],
  ]);
  return {
    desktop: result(checks.desktop, desktop),
    android: result(checks.android, android),
    ios: result(checks.ios, ios),
    vm: result(checks.vm, vm),
    web: result(checks.web, web, "UNVERIFIED"),
  };
}
