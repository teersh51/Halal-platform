import 'package:halal_investment_platform/core/constants/api_constants.dart';
import 'package:halal_investment_platform/data/models/investment_model.dart';
import 'package:halal_investment_platform/data/models/transaction_model.dart';
import 'package:halal_investment_platform/data/services/api_service.dart';

class InvestmentRepository {
  final ApiService _apiService = ApiService();

  Future<PortfolioSummary> getPortfolio() async {
    final response = await _apiService.get(ApiConstants.portfolio);
    return PortfolioSummary.fromJson(response);
  }

  Future<InvestmentModel> createInvestment(String projectId, double amount, String? notes) async {
    final response = await _apiService.post(
      ApiConstants.investments,
      body: {
        'project_id': projectId,
        'amount': amount,
        'notes': notes,
      },
    );
    return InvestmentModel.fromJson(response);
  }

  Future<List<TransactionModel>> getTransactionHistory() async {
    final response = await _apiService.get(ApiConstants.transactions);
    
    if (response != null) {
      return (response as List)
          .map((t) => TransactionModel.fromJson(t))
          .toList();
    }
    return [];
  }
  
  Future<Map<String, dynamic>> getMyStats() async {
    final response = await _apiService.get(ApiConstants.myStats);
    return response as Map<String, dynamic>;
  }
}
