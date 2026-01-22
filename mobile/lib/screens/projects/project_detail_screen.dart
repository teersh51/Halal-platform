import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:halal_investment_platform/providers/project_provider.dart';
import 'package:halal_investment_platform/data/models/project_model.dart';
import 'package:halal_investment_platform/core/utils/format_utils.dart';
import 'package:halal_investment_platform/widgets/common/disclaimer_banner.dart';
import 'package:percent_indicator/linear_percent_indicator.dart';

class ProjectDetailScreen extends StatefulWidget {
  final String projectId;

  const ProjectDetailScreen({super.key, required this.projectId});

  @override
  State<ProjectDetailScreen> createState() => _ProjectDetailScreenState();
}

class _ProjectDetailScreenState extends State<ProjectDetailScreen> {
  @override
  void initState() {
    super.initState();
    Future.microtask(() => 
      Provider.of<ProjectProvider>(context, listen: false).fetchProjectDetails(widget.projectId)
    );
  }

  void _showInvestDialog(BuildContext context, ProjectModel project) {
    final amountController = TextEditingController();
    
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      builder: (context) => Padding(
        padding: EdgeInsets.only(
          bottom: MediaQuery.of(context).viewInsets.bottom,
          left: 16,
          right: 16,
          top: 16,
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              'Invest in ${project.title}',
              style: Theme.of(context).textTheme.titleLarge,
            ),
            const SizedBox(height: 16),
            TextField(
              controller: amountController,
              keyboardType: const TextInputType.numberWithOptions(decimal: true),
              decoration: const InputDecoration(
                labelText: 'Amount (\$)',
                prefixText: '\$ ',
              ),
            ),
            const SizedBox(height: 16),
            ElevatedButton(
              onPressed: () async {
                final amount = double.tryParse(amountController.text);
                if (amount == null || amount <= 0) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    const SnackBar(content: Text('Please enter a valid amount')),
                  );
                  return;
                }

                // Close bottom sheet first
                Navigator.pop(context);

                // Show loading
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(content: Text('Processing investment...')),
                );

                final success = await Provider.of<InvestmentProvider>(context, listen: false)
                    .createInvestment(project.id, amount);

                if (success) {
                  if (context.mounted) {
                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(
                        content: Text('Investment successful!'),
                        backgroundColor: Colors.green,
                      ),
                    );
                    // Refresh project details
                    Provider.of<ProjectProvider>(context, listen: false)
                        .fetchProjectDetails(project.id);
                  }
                } else {
                  if (context.mounted) {
                    final error = Provider.of<InvestmentProvider>(context, listen: false).error;
                    ScaffoldMessenger.of(context).showSnackBar(
                      SnackBar(
                        content: Text('Failed: $error'),
                        backgroundColor: Colors.red,
                      ),
                    );
                  }
                }
              },
              child: const Text('Confirm Investment'),
            ),
            const SizedBox(height: 16),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Project Details'),
      ),
      body: Consumer<ProjectProvider>(
        builder: (context, provider, child) {
          if (provider.isLoading) {
            return const Center(child: CircularProgressIndicator());
          }

          final project = provider.selectedProject;
          if (project == null) {
            return const Center(child: Text('Project not found'));
          }

          return ListView(
            padding: const EdgeInsets.all(16),
            children: [
              // Disclaimer for every investment view
              const DisclaimerBanner(),
              const SizedBox(height: 16),
              
              // Header Info
              Text(
                project.title,
                style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 8),
              Row(
                children: [
                  Chip(label: Text(project.category ?? 'Investment')),
                  const SizedBox(width: 8),
                  Chip(
                    label: Text(project.status.toUpperCase()),
                    backgroundColor: Colors.green[100],
                  ),
                ],
              ),
              const SizedBox(height: 16),
              
              // Funding Progress
              Text(
                'Funding Progress',
                style: Theme.of(context).textTheme.titleMedium,
              ),
              const SizedBox(height: 8),
              LinearPercentIndicator(
                lineHeight: 14.0,
                percent: project.completionPercentage,
                center: Text(
                  FormatUtils.percentage(project.completionPercentage),
                  style: const TextStyle(fontSize: 10, fontWeight: FontWeight.bold),
                ),
                progressColor: Theme.of(context).primaryColor,
                backgroundColor: Colors.grey[200],
                barRadius: const Radius.circular(7),
                padding: EdgeInsets.zero,
              ),
              const SizedBox(height: 8),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    FormatUtils.currency(project.totalRaised),
                    style: const TextStyle(fontWeight: FontWeight.bold, color: Colors.green),
                  ),
                  Text('Goal: ${FormatUtils.currency(project.fundingGoal)}'),
                ],
              ),
              const SizedBox(height: 24),
              
              // Description
              Text(
                'About this Project',
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                project.description,
                style: Theme.of(context).textTheme.bodyMedium,
              ),
              // Spacer to allow scrolling above bottom button
              const SizedBox(height: 80),
            ],
          );
        },
      ),
      bottomSheet: Consumer<ProjectProvider>(
        builder: (context, provider, _) {
          final project = provider.selectedProject;
          if (project == null) return const SizedBox.shrink();

          return Container(
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              color: Colors.white,
              boxShadow: [
                BoxShadow(
                  color: Colors.black.withOpacity(0.1),
                  blurRadius: 10,
                  offset: const Offset(0, -5),
                ),
              ],
            ),
            child: ElevatedButton(
              onPressed: project.status == 'ACTIVE' 
                  ? () => _showInvestDialog(context, project)
                  : null,
              style: ElevatedButton.styleFrom(
                padding: const EdgeInsets.symmetric(vertical: 16),
              ),
              child: const Text('Invest Now'),
            ),
          );
        }
      ),
    );
  }
}
