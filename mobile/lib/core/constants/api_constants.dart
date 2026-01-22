class ApiConstants {
  // Use 10.0.2.2 for Android emulator to access localhost
  static const String baseUrl = 'http://10.0.2.2:8000/api';
  
  // Auth
  static const String login = '/auth/token';
  static const String register = '/auth/register';
  static const String refreshToken = '/auth/refresh';
  static const String userProfile = '/auth/me';
  
  // Projects
  static const String projects = '/projects';
  
  // Investments
  static const String investments = '/investments';
  static const String portfolio = '/investments/portfolio';
  
  // Reports
  static const String dashboard = '/reports/dashboard';
  static const String myStats = '/reports/my-stats';
  static const String transactions = '/reports/transactions';
}
