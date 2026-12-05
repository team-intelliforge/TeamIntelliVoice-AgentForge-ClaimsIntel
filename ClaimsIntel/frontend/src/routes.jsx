import { Navigate, Route, Routes } from "react-router-dom";
import AddPackagePage from "./Pages/AddPackagePage";
import ApprovalsPage from "./Pages/ApprovalsPage";
import AuditPage from "./Pages/AuditPage";
import ClaimDetailPage from "./Pages/ClaimDetailPage";
import ClaimFilingPage from "./Pages/ClaimFilingPage";
import DashboardPage from "./Pages/DashboardPage";
import InvestigationPage from "./Pages/InvestigationPage";
import LoginPage from "./Pages/LoginPage";
import MyClaimsPage from "./Pages/MyClaimsPage";
import NotFoundPage from "./Pages/NotFoundPage";
import PackagePreviewPage from "./Pages/PackagePreviewPage";
import QueuePage from "./Pages/QueuePage";
import UsersPage from "./Pages/UsersPage";
import WorkflowDetailPage from "./Pages/WorkflowDetailPage";
import WorkflowsPage from "./Pages/WorkflowsPage";

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/addPackage" />} />
      <Route path="/addPackage" element={<AddPackagePage />} />
      <Route path="/approvals" element={<ApprovalsPage />} />
      <Route path="/audit" element={<AuditPage />} />
      <Route path="/claimDetail" element={<ClaimDetailPage />} />
      <Route path="/claimFiling" element={<ClaimFilingPage />} />
      <Route path="/dashboard" element={<DashboardPage />} />
      <Route path="/investigation" element={<InvestigationPage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/myClaims" element={<MyClaimsPage />} />
      <Route path="/notFound" element={<NotFoundPage />} />
      <Route path="/packagePreview" element={<PackagePreviewPage />} />
      <Route path="/queue" element={<QueuePage />} />
      <Route path="/users" element={<UsersPage />} />
      <Route path="/workflowDetail" element={<WorkflowDetailPage />} />
      <Route path="/workflows" element={<WorkflowsPage />} />
    </Routes>
  );
}
