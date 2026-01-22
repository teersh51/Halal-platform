class InvestmentModel {
  final String id;
  final String projectId;
  final String investorId;
  final double amount;
  final String status;
  final DateTime investmentDate;
  final String? notes;

  // Additional fields for portfolio view
  final String? projectTitle;
  final String? projectStatus;

  InvestmentModel({
    required this.id,
    required this.projectId,
    required this.investorId,
    required this.amount,
    required this.status,
    required this.investmentDate,
    this.notes,
    this.projectTitle,
    this.projectStatus,
  });

  factory InvestmentModel.fromJson(Map<String, dynamic> json) {
    return InvestmentModel(
      id: json['id'],
      projectId: json['project_id'],
      investorId: json['investor_id'],
      amount: double.parse(json['amount'].toString()),
      status: json['status'],
      investmentDate: DateTime.parse(json['investment_date']),
      notes: json['notes'],
      projectTitle: json['project_title'],
      projectStatus: json['project_status'],
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'project_id': projectId,
      'investor_id': investorId,
      'amount': amount,
      'status': status,
      'investment_date': investmentDate.toIso8601String(),
      'notes': notes,
    };
  }
}

class PortfolioSummary {
  final double totalInvested;
  final int activeInvestments;
  final int totalProjects;
  final double totalReturns;
  final List<InvestmentModel> investments;

  PortfolioSummary({
    required this.totalInvested,
    required this.activeInvestments,
    required this.totalProjects,
    required this.totalReturns,
    required this.investments,
  });

  factory PortfolioSummary.fromJson(Map<String, dynamic> json) {
    return PortfolioSummary(
      totalInvested: double.parse(json['total_invested'].toString()),
      activeInvestments: json['active_investments'],
      totalProjects: json['total_projects'],
      totalReturns: double.parse(json['total_returns'].toString()),
      investments: (json['investments'] as List)
          .map((i) => InvestmentModel.fromJson(i))
          .toList(),
    );
  }
}
