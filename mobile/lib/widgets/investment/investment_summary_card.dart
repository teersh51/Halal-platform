import 'package:flutter/material.dart';
import 'package:halal_investment_platform/core/utils/format_utils.dart';

class InvestmentSummaryCard extends StatelessWidget {
  final double totalInvested;
  final double totalReturns;
  final int activeInvestments;

  const InvestmentSummaryCard({
    super.key,
    required this.totalInvested,
    required this.totalReturns,
    required this.activeInvestments,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          children: [
            Text(
              'Total Portfolio Value',
              style: Theme.of(context).textTheme.titleMedium?.copyWith(
                color: Colors.grey[600],
              ),
            ),
            const SizedBox(height: 8),
            Text(
              FormatUtils.currency(totalInvested + totalReturns),
              style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                fontWeight: FontWeight.bold,
                color: Theme.of(context).primaryColor,
              ),
            ),
            const SizedBox(height: 24),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceAround,
              children: [
                _buildStat(
                  context,
                  'Invested',
                  FormatUtils.currency(totalInvested),
                  Colors.blue,
                ),
                _buildStat(
                  context,
                  'Returns',
                  FormatUtils.currency(totalReturns),
                  Colors.amber[800]!,
                ),
                _buildStat(
                  context,
                  'Active',
                  activeInvestments.toString(),
                  Colors.green,
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildStat(BuildContext context, String label, String value, Color color) {
    return Column(
      children: [
        Text(
          value,
          style: TextStyle(
            fontWeight: FontWeight.bold,
            fontSize: 16,
            color: color,
          ),
        ),
        const SizedBox(height: 4),
        Text(
          label,
          style: const TextStyle(
            color: Colors.grey,
            fontSize: 12,
          ),
        ),
      ],
    );
  }
}
