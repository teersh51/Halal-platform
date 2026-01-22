import { useEffect, useState } from 'react';
import { useRouter } from 'next/router';
import Header from '@/components/Header';
import api from '@/lib/api';

export default function Dashboard() {
    const router = useRouter();
    const [user, setUser] = useState<any>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchUser = async () => {
            try {
                const response = await api.get('/auth/me');
                setUser(response.data);
            } catch (error) {
                router.push('/login');
            } finally {
                setLoading(false);
            }
        };
        fetchUser();
    }, [router]);

    if (loading) return <div>Loading...</div>;

    return (
        <>
            <Header />
            <main className="container mx-auto px-4 py-8 flex-grow">
                <div className="bg-white rounded-xl shadow-md p-6 mb-8">
                    <h1 className="text-3xl font-bold mb-2">Welcome, {user?.full_name}</h1>
                    <p className="text-gray-600 capitalize">Role: {user?.user_type}</p>
                </div>

                <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                    <DashboardCard
                        title="My Investments"
                        value="$0.00"
                        link="/portfolio"
                        color="bg-green-500"
                    />
                    <DashboardCard
                        title="Active Projects"
                        value="0"
                        link="/projects"
                        color="bg-blue-500"
                    />
                    <DashboardCard
                        title="Total Returns"
                        value="$0.00"
                        link="/portfolio"
                        color="bg-amber-500"
                    />
                </div>
            </main>
        </>
    );
}

function DashboardCard({ title, value, link, color }: any) {
    return (
        <div className="bg-white rounded-xl shadow-md p-6 hover:shadow-lg transition-shadow">
            <h3 className="text-gray-500 text-sm font-medium mb-2">{title}</h3>
            <div className={`text-3xl font-bold mb-4 text-gray-800`}>{value}</div>
            <a href={link} className={`text-sm font-medium text-blue-600 hover:text-blue-800`}>
                View Details &rarr;
            </a>
        </div>
    );
}
