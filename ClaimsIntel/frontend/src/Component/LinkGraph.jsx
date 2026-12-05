// Mock link graph: lists related claims from GET /claims/{id}/graph (Spanner Graph in production).
export default function LinkGraph({ related = [] }) {
  return <ul data-component="LinkGraph">{related.map((c) => <li key={c}>{c}</li>)}</ul>;
}
