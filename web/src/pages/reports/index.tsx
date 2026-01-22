import { useEffect, useState } from 'react';
import Header from '@/components/Header';
import { Line } from 'react-chartjs-2'; // Mocking usage, likely need to install chart.js
import 'chart.js/auto';

export default function Reports() {
    return (
        <>
            <Header />
            <main className="container mx-auto px-4 py-8 flex-grow">
                <h1 className="text-3xl font-bold mb-8">Performance Reports</h1>

                <div className="bg-white p-8 rounded-xl shadow mb-8 text-center">
                    <h2 className="text-xl mb-4">Investment Growth</h2>
                    <div className="h-64 bg-gray-100 rounded flex items-center justify-center">
                        {/* Chart placeholder */}
                        <span className="text-gray-500">Chart Visualization Placeholder</span>
                    </div>
                </div>
            </main>
        </>
    );
}
