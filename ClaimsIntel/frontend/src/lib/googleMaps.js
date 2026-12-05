// Google Maps JS API loader (MOCK). Real setup: load
//   https://maps.googleapis.com/maps/api/js?key=<VITE_GOOGLE_MAPS_BROWSER_KEY>
// with a browser key restricted by HTTP referrer. Without a key the map is skipped.
export const MAPS_KEY = import.meta.env.VITE_GOOGLE_MAPS_BROWSER_KEY ?? "";

export async function loadMaps() {
  if (!MAPS_KEY) return null; // run without a map
  throw new Error("Google Maps loading is not wired in this sample.");
}
