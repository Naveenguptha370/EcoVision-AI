import { useEffect, useState } from 'react';
import { api } from '../lib/api';
import { useAuth } from '../context/AuthContext';
import type { AdminOverview, User } from '../types';
import { Card, ErrorBanner, Spinner } from '../components/ui/UiPrimitives';

export function AdminDashboardPage() {
  const { user } = useAuth();
  const [overview, setOverview] = useState<AdminOverview | null>(null);
  const [users, setUsers] = useState<User[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!user || user.role !== 'admin') {
      setLoading(false);
      return;
    }
    Promise.all([api.adminOverview(), api.adminUsers()])
      .then(([ov, us]) => {
        setOverview(ov);
        setUsers(us);
      })
      .catch((err) => setError(err instanceof Error ? err.message : 'Admin request failed.'))
      .finally(() => setLoading(false));
  }, [user]);

  if (!user || user.role !== 'admin') {
    return <ErrorBanner message="Administrator privileges are required to view this page." />;
  }
  if (loading) return <Spinner label="Loading admin console..." />;
  if (error || !overview) return <ErrorBanner message={error || 'Unable to load admin overview.'} />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Admin Dashboard</h1>
        <p className="text-sm text-slate-600">System health, usage statistics, model status, and user management.</p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card><p className="text-xs text-slate-500">Total Users</p><p className="text-2xl font-bold">{overview.total_users}</p></Card>
        <Card><p className="text-xs text-slate-500">Classifications</p><p className="text-2xl font-bold">{overview.total_classifications}</p></Card>
        <Card><p className="text-xs text-slate-500">Uncertainty Rate</p><p className="text-2xl font-bold">{overview.uncertain_rate}%</p></Card>
        <Card><p className="text-xs text-slate-500">System Health</p><p className="text-2xl font-bold text-emerald-700 capitalize">{overview.system_status}</p></Card>
      </div>

      <Card className="space-y-3 overflow-x-auto">
        <h2 className="text-base font-semibold text-slate-900">Registered Users</h2>
        <table className="w-full text-left text-sm">
          <thead className="border-b border-slate-200 text-xs uppercase text-slate-500">
            <tr>
              <th className="py-2 pr-4">Name</th>
              <th className="py-2 pr-4">Email</th>
              <th className="py-2 pr-4">Role</th>
              <th className="py-2">Status</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {users.map((u) => (
              <tr key={u.id}>
                <td className="py-2.5 pr-4 font-medium">{u.full_name}</td>
                <td className="py-2.5 pr-4 text-slate-600">{u.email}</td>
                <td className="py-2.5 pr-4 capitalize">{u.role}</td>
                <td className="py-2.5">{u.is_active ? 'Active' : 'Disabled'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
}
