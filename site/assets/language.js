const preferred = navigator.languages?.length ? navigator.languages : [navigator.language];
let target = "en";
for (const tag of preferred) {
  const parts = (tag || "").toLowerCase().split("-");
  if (parts[0] === "zh") {
    const traditional = parts.includes("hant") || (!parts.includes("hans") && parts.some(part => ["tw", "hk", "mo"].includes(part)));
    target = traditional ? "zh-Hant" : "zh-Hans";
    break;
  }
  if (parts[0] === "ja" || parts[0] === "en") {
    target = parts[0];
    break;
  }
}
location.replace("/" + target + "/");
