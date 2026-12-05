import { expect, it } from "vitest";
import { API_BASE } from "./apiConfig";

it("has an API base", () => expect(API_BASE).toContain("/api/v1"));
