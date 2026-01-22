import Link from 'next/link';
import { useRouter } from 'next/router';
import { useEffect, useState } from 'react';

export default function Header() {
    const router = useRouter();
    const [isAuthenticated, setIsAuthenticated] = useState(false);

    useEffect(() => {
        const token = localStorage.getItem('token');
        setIsAuthenticated(!!token);
    }, []);

    const handleLogout = () => {
        localStorage.removeItem('token');
        setIsAuthenticated(false);
        router.push('/login');
    };

    return (
        <header className="bg-white shadow-sm sticky top-0 z-50">
            <div className="container mx-auto px-4 h-16 flex items-center justify-between">
                <Link href="/" className="text-2xl font-bold text-[#1E88E5]">
                    HalalInvest
                </Link>

                <nav className="hidden md:flex items-center space-x-6">
                    <Link href="/projects" className="text-gray-600 hover:text-[#1E88E5] font-medium">
                        Projects
                    </Link>
                    <Link href="/how-it-works" className="text-gray-600 hover:text-[#1E88E5] font-medium">
                        How it Works
                    </Link>
                    {isAuthenticated && (
                        <Link href="/dashboard" className="text-gray-600 hover:text-[#1E88E5] font-medium">
                            Dashboard
                        </Link>
                    )}
                </nav>

                <div className="flex items-center space-x-4">
                    {isAuthenticated ? (
                        <button
                            onClick={handleLogout}
                            className="px-4 py-2 border border-red-500 text-red-500 rounded-lg hover:bg-red-50 transition-colors"
                        >
                            Logout
                        </button>
                    ) : (
                        <>
                            <Link href="/login" className="text-gray-600 hover:text-[#1E88E5] font-medium">
                                Login
                            </Link>
                            <Link
                                href="/register"
                                className="px-4 py-2 bg-[#1E88E5] text-white rounded-lg hover:bg-[#1565C0] transition-colors"
                            >
                                Get Started
                            </Link>
                        </>
                    )}
                </div>
            </div>
        </header>
    );
}
