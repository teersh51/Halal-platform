import Link from 'next/link';

interface ProjectProps {
    id: string;
    title: string;
    description: string;
    funding_goal: number;
    total_raised: number;
    platform_participation: number;
    status: string;
}

export default function ProjectCard({ project }: { project: ProjectProps }) {
    const percentage = Math.min((project.total_raised / project.funding_goal) * 100, 100);

    return (
        <div className="bg-white rounded-xl shadow-md overflow-hidden hover:shadow-lg transition-all duration-300 border border-gray-100">
            <div className="p-6">
                <div className="flex justify-between items-start mb-4">
                    <span className={`px-3 py-1 rounded-full text-xs font-bold uppercase ${project.status === 'active' ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800'
                        }`}>
                        {project.status}
                    </span>
                    <span className="text-xs text-gray-500">
                        Platform Share: {project.platform_participation}%
                    </span>
                </div>

                <h3 className="text-xl font-bold mb-2 text-gray-900">{project.title}</h3>
                <p className="text-gray-600 mb-6 line-clamp-2">{project.description}</p>

                <div className="mb-4">
                    <div className="flex justify-between text-sm mb-2">
                        <span className="font-bold text-green-600">${project.total_raised.toLocaleString()}</span>
                        <span className="text-gray-500">Goal: ${project.funding_goal.toLocaleString()}</span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                        <div
                            className="bg-green-500 h-2 rounded-full transition-all duration-500"
                            style={{ width: `${percentage}%` }}
                        ></div>
                    </div>
                </div>

                <Link
                    href={`/projects/${project.id}`}
                    className="block w-full text-center py-2 border border-[#1E88E5] text-[#1E88E5] rounded-lg font-medium hover:bg-[#1E88E5] hover:text-white transition-colors"
                >
                    View Details
                </Link>
            </div>
        </div>
    );
}
