import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:halal_investment_platform/providers/investment_provider.dart';
import 'package:halal_investment_platform/core/utils/format_utils.dart';

class TransactionHistoryScreen extends StatefulWidget {
  const TransactionHistoryScreen({super.key});

  @override
  State<TransactionHistoryScreen> createState() => _TransactionHistoryScreenState();
}

class _TransactionHistoryScreenState extends State<TransactionHistoryScreen> {
  @override
  void initState() {
    super.initState();
    Future.microtask(() => 
      Provider.of<InvestmentProvider>(context, listen: false).fetchTransactions()
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Transaction History'),
      ),
      body: Consumer<InvestmentProvider>(
        builder: (context, provider, _) {
          if (provider.isLoading && provider.transactions.isEmpty) {
            return const Center(child: CircularProgressIndicator());
          }

          if (provider.transactions.isEmpty) {
            return const Center(child: Text('No transactions found'));
          }

          return RefreshIndicator(
            onRefresh: () async => await provider.fetchTransactions(),
            child: ListView.separated(
              itemCount: provider.transactions.length,
              separatorBuilder: (_, __) => const Divider(height: 1),
              itemBuilder: (context, index) {
                final transaction = provider.transactions[index];
                final isCredit = transaction.isCredit;
                
                return ListTile(
                  leading: CircleAvatar(
                    backgroundColor: isCredit ? Colors.green[100] : Colors.blue[100],
                    child: Icon(
                      isCredit ? Colors.arrow_downward : Colors.arrow_upward,
                      color: isCredit ? Colors.green : Colors.blue,
                    ),
                  ),
                  title: Text(
                    transaction.actionType.replaceAll('_', ' ').toUpperCase(),
                    style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14),
                  ),
                  subtitle: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(transaction.description),
                      Text(
                        FormatUtils.dateTime(transaction.createdAt),
                        style: TextStyle(fontSize: 12, color: Colors.grey[600]),
                      ),
                    ],
                  ),
                );
              },
            ),
          );
        },
      ),
    );
  }
}
