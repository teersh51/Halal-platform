import Head from 'next/head';
import Link from 'next/link';
import Header from '@/components/Header';

export default function Home() {
  return (
    <>
      <Header />
      <main className="flex-grow">
        {/* Hero Section */}
        <section className="bg-gradient-to-r from-[#1E88E5] to-[#1565C0] text-white py-20">
          <div className="container mx-auto px-4 text-center">
            <h1 className="text-4xl md:text-6xl font-bold mb-6">
              Invest in the Future, <br /> The Halal Way
            </h1>
            <p className="text-xl md:text-2xl mb-8 opacity-90 max-w-2xl mx-auto">
              Connect with vetted, Sharia-compliant projects. Earn ethical profits through real business partnerships.
            </p>
            <div className="flex flex-col md:flex-row justify-center gap-4">
              <Link
                href="/projects"
                className="px-8 py-3 bg-white text-[#1E88E5] font-bold rounded-lg hover:bg-gray-100 transition-colors"
              >
                Browse Projects
              </Link>
              <Link
                href="/register"
                className="px-8 py-3 bg-transparent border-2 border-white text-white font-bold rounded-lg hover:bg-white/10 transition-colors"
              >
                Start Investing
              </Link>
            </div>
          </div>
        </section>

        {/* Features Section */}
        <section className="py-16">
          <div className="container mx-auto px-4">
            <h2 className="text-3xl font-bold text-center mb-12 text-gray-800">Why Choose Us?</h2>
            <div className="grid md:grid-cols-3 gap-8">
              <FeatureCard
                icon="⚖️"
                title="Sharia Compliant"
                description="Strict adherence to Islamic finance principles. No Riba, no Gharar, no Haram industries."
              />
              <FeatureCard
                icon="🤝"
                title="Profit Sharing"
                description="Based on Mudarabah and Musharakah models. We share risks and rewards fairly."
              />
              <FeatureCard
                icon="📊"
                title="Transparent"
                description="Real-time reporting and full visibility into where your money goes and how it performs."
              />
            </div>
          </div>
        </section>
      </main>

      <footer className="bg-gray-900 text-white py-8">
        <div className="container mx-auto px-4 text-center text-gray-400">
          <p>&copy; 2026 Halal Investment Platform. All rights reserved.</p>
        </div>
      </footer>
    </>
  );
}

function FeatureCard({ icon, title, description }: { icon: string, title: string, description: string }) {
  return (
    <div className="p-6 bg-white rounded-xl shadow-md text-center hover:shadow-lg transition-shadow">
      <div className="text-4xl mb-4">{icon}</div>
      <h3 className="text-xl font-bold mb-2 text-gray-800">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}
