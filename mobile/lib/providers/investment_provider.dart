import 'package:flutter/material.dart';
import 'package:halal_investment_platform/data/models/investment_model.dart';
import 'package:halal_investment_platform/data/models/transaction_model.dart';
import 'package:halal_investment_platform/data/repositories/investment_repository.dart';

class InvestmentProvider extends ChangeNotifier {
  final InvestmentRepository _repository = InvestmentRepository();
  
  PortfolioSummary? _portfolio;
  List<TransactionModel> _transactions = [];
  Map<String, dynamic>? _myStats;
  bool _isLoading = false;
  String? _error;

  PortfolioSummary? get portfolio => _portfolio;
  List<TransactionModel> get transactions => _transactions;
  Map<String, dynamic>? get myStats => _myStats;
  bool get isLoading => _isLoading;
  String? get error => _error;

  Future<void> fetchPortfolio() async {
    _setLoading(true);
    _error = null;

    try {
      _portfolio = await _repository.getPortfolio();
    } catch (e) {
      _error = e.toString().replaceAll('Exception: ', '');
    } finally {
      _setLoading(false);
    }
  }

  Future<bool> createInvestment(String projectId, double amount) async {
    _setLoading(true);
    _error = null;

    try {
      await _repository.createInvestment(projectId, amount, null);
      await fetchPortfolio(); // Refresh portfolio
      return true;
    } catch (e) {
      _error = e.toString().replaceAll('Exception: ', '');
      return false;
    } finally {
      _setLoading(false);
    }
  }

  Future<void> fetchTransactions() async {
    _setLoading(true);
    try {
      _transactions = await _repository.getTransactionHistory();
    } catch (e) {
      print('Error fetching transactions: $e');
    } finally {
      _setLoading(false);
    }
  }

  Future<void> fetchStats() async {
    try {
      _myStats = await _repository.getMyStats();
      notifyListeners();
    } catch (e) {
      print('Error fetching stats: $e');
    }
  }

  void _setLoading(bool value) {
    _isLoading = value;
    notifyListeners();
  }
}
