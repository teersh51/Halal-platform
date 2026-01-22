import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:halal_investment_platform/providers/investment_provider.dart';
import 'package:halal_investment_platform/widgets/investment/investment_summary_card.dart';
import 'package:halal_investment_platform/core/utils/format_utils.dart';

class PortfolioScreen extends StatefulWidget {
  const PortfolioScreen({super.key});

  @override
  State<PortfolioScreen> createState() => _PortfolioScreenState();
}

class _PortfolioScreenState extends State<PortfolioScreen> {
  @override
  void initState() {
    super.initState();
    Future.microtask(() => 
      Provider.of<InvestmentProvider>(context, listen: false).fetchPortfolio()
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('My Portfolio'),
      ),
      body: Consumer<InvestmentProvider>(
        builder: (context, provider, _) {
          if (provider.isLoading) {
            return const Center(child: CircularProgressIndicator());
          }

          final portfolio = provider.portfolio;
          if (portfolio == null) {
            return const Center(child: Text('No portfolio data available'));
          }

          return RefreshIndicator(
            onRefresh: () async => await provider.fetchPortfolio(),
            child: ListView(
              padding: const EdgeInsets.all(16),
              children: [
                InvestmentSummaryCard(
                  totalInvested: portfolio.totalInvested,
                  totalReturns: portfolio.totalReturns,
                  activeInvestments: portfolio.activeInvestments,
                ),
                const SizedBox(height: 24),
                
                Text(
                  'Your Investments',
                  style: Theme.of(context).textTheme.titleLarge?.copyWith(
                    fontWeight: FontWeight.bold,
                  ),
                ),
                const SizedBox(height: 16),
                
                if (portfolio.investments.isEmpty)
                  const Center(
                    child: Padding(
                      padding: EdgeInsets.all(32.0),
                      child: Text('No active investments yet.'),
                    ),
                  )
                else
                  ...portfolio.investments.map((inv) => Card(
                    margin: const EdgeInsets.only(bottom: 12),
                    child: ListTile(
                      title: Text(
                        inv.projectTitle ?? 'Unknown Project',
                        style: const TextStyle(fontWeight: FontWeight.bold),
                      ),
                      subtitle: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          const SizedBox(height: 4),
                          Text('Invested: ${FormatUtils.currency(inv.amount)}'),
                          Text(
                            'Date: ${FormatUtils.date(inv.investmentDate)}',
                            style: const TextStyle(fontSize: 12),
                          ),
                        ],
                      ),
                      trailing: Chip(
                        label: Text(
                          inv.status.toUpperCase(),
                          style: const TextStyle(fontSize: 10, color: Colors.white),
                        ),
                        backgroundColor: inv.status == 'active' 
                            ? Colors.green 
                            : Colors.orange,
                        padding: EdgeInsets.zero,
                      ),
                    ),
                  )).toList(),
              ],
            ),
          );
        },
      ),
    );
  }
}
