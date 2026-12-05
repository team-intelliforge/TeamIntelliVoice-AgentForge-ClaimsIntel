import { useEffect, useState } from "react";
import { api } from "../apiClient";
import Card from "../Component/Card";
import { formatAmount } from "../lib/format";

// Mock screen: lists claims from the mock backend.
export default function MyClaimsPage() {
  const [claims, setClaims] = useState([]);
  useEffect(() => {
    api("/claims").then(setClaims);
  }, []);
  return (
    <Card title="My claims">
      <ul>
        {claims.map((c) => (
          <li key={c.claim_id}>
            {c.claim_id}: {formatAmount(c.amount)} → {c.verdict}
          </li>
        ))}
      </ul>
    </Card>
  );
}
