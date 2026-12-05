import { Navigate, Route, Routes } from "react-router-dom";
import BlueprintPage from "./Pages/BlueprintPage";
import ExportPage from "./Pages/ExportPage";
import InterviewPage from "./Pages/InterviewPage";
import LoginPage from "./Pages/LoginPage";
import ManualsPage from "./Pages/ManualsPage";
import NotFoundPage from "./Pages/NotFoundPage";
import ProcessesPage from "./Pages/ProcessesPage";
import ReviewPage from "./Pages/ReviewPage";
import VersionsPage from "./Pages/VersionsPage";

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/blueprint" />} />
      <Route path="/blueprint" element={<BlueprintPage />} />
      <Route path="/export" element={<ExportPage />} />
      <Route path="/interview" element={<InterviewPage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/manuals" element={<ManualsPage />} />
      <Route path="/notFound" element={<NotFoundPage />} />
      <Route path="/processes" element={<ProcessesPage />} />
      <Route path="/review" element={<ReviewPage />} />
      <Route path="/versions" element={<VersionsPage />} />
    </Routes>
  );
}
