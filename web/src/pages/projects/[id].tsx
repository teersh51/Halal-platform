import { useEffect, useState } from 'react';
import { useRouter } from 'next/router';
import Header from '@/components/Header';
import api from '@/lib/api';

export default function ProjectDetail() {
    const router = useRouter();
    const { id } = router.query;
    const [project, setProject] = useState<any>(null);
    const [loading, setLoading] = useState(true);
    const [amount, setAmount] = useState('');

    useEffect(() => {
        if (!id) return;
        const fetchProject = async () => {
            try {
                const response = await api.get(`/projects/${id}`);
                setProject(response.data);
            } catch (error) {
                console.error('Failed to fetch project', error);
            } finally {
                setLoading(false);
            }
        };
        fetchProject();
    }, [id]);

    const handleInvest = async () => {
        try {
            if (!amount) return;
            await api.post('/investments/', {
                project_id: project.id,
                amount: parseFloat(amount)
            });
            alert('Investment successful!');
            router.push('/dashboard');
        } catch (error: any) {
            alert('Investment failed: ' + (error.response?.data?.detail || 'Unknown error'));
        }
    };

    if (loading) return <div>Loading...</div>;
    if (!project) return <div>Project not found</div>;

    return (
        <>
            <Header />
            <main className="container mx-auto px-4 py-8 flex-grow">
                <div className="card max-w-4xl mx-auto">
                    <div className="relative h-64 bg-gray-200 rounded-xl mb-8 overflow-hidden">
                        {/* Placeholder for project image */}
                        <div className="absolute inset-0 flex items-center justify-center text-gray-500">
                            Project Image
                        </div>
                    </div>

                    <div className="flex justify-between items-start mb-6">
                        <div>
                            <h1 className="text-3xl font-bold mb-2">{project.title}</h1>
                            <p className="text-gray-500">Location: {project.location}</p>
                        </div>
                        <span className="px-4 py-2 bg-green-100 text-green-800 rounded-full font-bold">
                            {project.status.toUpperCase()}
                        </span>
                    </div>

                    <div className="grid md:grid-cols-3 gap-8 mb-8">
                        <Stat label="Total Raised" value={`$${project.total_raised?.toLocaleString()}`} />
                        <Stat label="Funding Goal" value={`$${project.funding_goal?.toLocaleString()}`} />
                        <Stat label="Min Investment" value={`$${project.min_investment_amount?.toLocaleString()}`} />
                    </div>

                    <div className="prose max-w-none mb-8">
                        <h3 className="text-xl font-bold mb-4">About Project</h3>
                        <p>{project.description}</p>
                        <h3 className="text-xl font-bold mt-6 mb-4">Risk Disclosures</h3>
                        <p className="text-sm text-gray-600">
                            All investments carry risks. This platform facilitates Mudarabah/Musharakah partnerships.
                            Profits are estimated and not guaranteed. Capital is at risk.
                        </p>
                    </div>

                    <div className="border-t pt-8">
                        <h3 className="text-xl font-bold mb-4">Invest in this Project</h3>
                        <div className="flex gap-4">
                            <input
                                type="number"
                                placeholder="Enter amount"
                                className="input-field max-w-xs mb-0"
                                value={amount}
                                onChange={(e) => setAmount(e.target.value)}
                            />
                            <button
                                onClick={handleInvest}
                                className="btn btn-primary"
                            >
                                Confirm Investment
                            </button>
                        </div>
                    </div>
                </div>
            </main>
        </>
    );
}

function Stat({ label, value }: { label: string, value: string }) {
    return (
        <div className="bg-gray-50 p-4 rounded-lg">
            <div className="text-sm text-gray-500 mb-1">{label}</div>
            <div className="text-xl font-bold text-gray-900">{value}</div>
        </div>
    );
}
