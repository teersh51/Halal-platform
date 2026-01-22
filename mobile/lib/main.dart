import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:halal_investment_platform/core/theme/app_theme.dart';
import 'package:halal_investment_platform/providers/auth_provider.dart';
import 'package:halal_investment_platform/providers/project_provider.dart';
import 'package:halal_investment_platform/providers/investment_provider.dart';
import 'package:halal_investment_platform/screens/auth/login_screen.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:halal_investment_platform/core/localization/app_localizations.dart';
import 'package:halal_investment_platform/screens/home/dashboard_screen.dart';

void main() {
  runApp(const HalalInvestmentApp());
}

class HalalInvestmentApp extends StatelessWidget {
  const HalalInvestmentApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => AuthProvider()),
        ChangeNotifierProvider(create: (_) => ProjectProvider()),
        ChangeNotifierProvider(create: (_) => InvestmentProvider()),
      ],
      child: MaterialApp(
        title: 'Halal Investment Platform',
        debugShowCheckedModeBanner: false,
        theme: AppTheme.lightTheme,
        darkTheme: AppTheme.darkTheme,
        themeMode: ThemeMode.system,
        // Localization
        locale: const Locale('en'), // Default to English for now, can be switched
        supportedLocales: const [
          Locale('en'),
          Locale('ar'),
        ],
        localizationsDelegates: const [
          AppLocalizationsDelegate(),
          GlobalMaterialLocalizations.delegate,
          GlobalWidgetsLocalizations.delegate,
          GlobalCupertinoLocalizations.delegate,
        ],
        home: const AuthWrapper(),
      ),
    );
  }
}

class AuthWrapper extends StatefulWidget {
  const AuthWrapper({super.key});

  @override
  State<AuthWrapper> createState() => _AuthWrapperState();
}

class _AuthWrapperState extends State<AuthWrapper> {
  @override
  void initState() {
    super.initState();
    // Check authentication status on startup
    Future.microtask(() => 
      Provider.of<AuthProvider>(context, listen: false).checkAuthStatus()
    );
  }

  @override
  Widget build(BuildContext context) {
    return Consumer<AuthProvider>(
      builder: (context, auth, _) {
        if (auth.isLoading) {
          return const Scaffold(
            body: Center(child: CircularProgressIndicator()),
          );
        }
        
        return auth.isAuthenticated 
            ? const DashboardScreen() 
            : const LoginScreen();
      },
    );
  }
}
