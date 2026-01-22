import { useEffect, useState } from 'react';
import Header from '@/components/Header';
import api from '@/lib/api';

export default function AdminDashboard() {
    const [stats, setStats] = useState<any>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchStats = async () => {
            try {
                // Mock stats or fetch if API ready
                setStats({
                    total_users: 150,
                    total_projects: 12,
                    total_invested: 500000,
                    platform_revenue: 100000
                });
            } finally {
                setLoading(false);
            }
        };
        fetchStats();
    }, []);

    return (
        <>
            <Header />
            <main className="container mx-auto px-4 py-8 flex-grow">
                <h1 className="text-3xl font-bold mb-8">Admin Dashboard</h1>

                <div className="grid md:grid-cols-4 gap-6 mb-12">
                    <StatCard title="Total Users" value={stats?.total_users} />
                    <StatCard title="Total Projects" value={stats?.total_projects} />
                    <StatCard title="Total Invested" value={`$${stats?.total_invested?.toLocaleString()}`} />
                    <StatCard title="Platform Revenue" value={`$${stats?.platform_revenue?.toLocaleString()}`} />
                </div>

                <div className="bg-white rounded-xl shadow p-6">
                    <h2 className="text-xl font-bold mb-4">Recent Activity</h2>
                    <table className="w-full">
                        <thead>
                            <tr className="text-left border-b">
                                <th className="pb-3">User</th>
                                <th className="pb-3">Action</th>
                                <th className="pb-3">Date</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr className="border-b">
                                <td className="py-3">John Doe</td>
                                <td className="py-3">Invested in Project A</td>
                                <td className="py-3">2026-01-08</td>
                            </tr>
                            <tr>
                                <td className="py-3">Jane Smith</td>
                                <td className="py-3">Registered</td>
                                <td className="py-3">2026-01-08</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </main>
        </>
    );
}

function StatCard({ title, value }: { title: string, value: string }) {
    return (
        <div className="bg-white p-6 rounded-xl shadow border-l-4 border-[#1E88E5]">
            <div className="text-gray-500 text-sm mb-1">{title}</div>
            <div className="text-2xl font-bold">{value}</div>
        </div>
    );
}
