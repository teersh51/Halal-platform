import 'package:flutter/material.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:jwt_decoder/jwt_decoder.dart';
import 'package:halal_investment_platform/data/models/user_model.dart';
import 'package:halal_investment_platform/data/services/api_service.dart';
import 'package:halal_investment_platform/core/constants/api_constants.dart';

enum AuthStatus { initial, authenticated, unauthenticated }

class AuthProvider extends ChangeNotifier {
  final ApiService _apiService = ApiService();
  final FlutterSecureStorage _storage = const FlutterSecureStorage();

  UserModel? _user;
  AuthStatus _status = AuthStatus.initial;
  bool _isLoading = false;
  String? _error;

  UserModel? get user => _user;
  AuthStatus get status => _status;
  bool get isAuthenticated => _status == AuthStatus.authenticated;
  bool get isLoading => _isLoading;
  String? get error => _error;

  Future<void> checkAuthStatus() async {
    _setLoading(true);
    try {
      final token = await _storage.read(key: 'jwt_token');
      
      if (token != null && !JwtDecoder.isExpired(token)) {
        await _fetchUserProfile();
        _status = AuthStatus.authenticated;
      } else {
        _status = AuthStatus.unauthenticated;
        await _storage.delete(key: 'jwt_token');
      }
    } catch (e) {
      _status = AuthStatus.unauthenticated;
      _error = e.toString();
    } finally {
      _setLoading(false);
    }
  }

  Future<bool> login(String username, String password) async {
    _setLoading(true);
    _error = null;
    
    try {
      final response = await _apiService.postUrlEncoded(
        ApiConstants.login,
        {
          'username': username, // OAuth2 expects 'username', which is email
          'password': password,
        },
      );

      if (response != null && response['access_token'] != null) {
        final token = response['access_token'];
        await _storage.write(key: 'jwt_token', value: token);
        
        await _fetchUserProfile();
        _status = AuthStatus.authenticated;
        notifyListeners();
        return true;
      } else {
        _error = 'Invalid response from server';
        return false;
      }
    } catch (e) {
      _error = e.toString().replaceAll('Exception: ', '');
      return false;
    } finally {
      _setLoading(false);
    }
  }

  Future<bool> register({
    required String email,
    required String password,
    required String fullName,
    String? phoneNumber,
    required String userType,
  }) async {
    _setLoading(true);
    _error = null;

    try {
      await _apiService.post(
        ApiConstants.register,
        body: {
          'email': email,
          'password': password,
          'full_name': fullName,
          'phone_number': phoneNumber,
          'user_type': userType,
        },
      );
      
      // Auto login after successful registration
      return await login(email, password);
    } catch (e) {
      _error = e.toString().replaceAll('Exception: ', '');
      return false;
    } finally {
      _setLoading(false);
    }
  }

  Future<void> logout() async {
    await _storage.delete(key: 'jwt_token');
    _user = null;
    _status = AuthStatus.unauthenticated;
    notifyListeners();
  }

  Future<void> _fetchUserProfile() async {
    try {
      final userData = await _apiService.get(ApiConstants.userProfile);
      if (userData != null) {
        _user = UserModel.fromJson(userData);
      }
    } catch (e) {
      print('Error fetching profile: $e');
      // Non-critical error, user is still authenticated via token
    }
  }

  void _setLoading(bool value) {
    _isLoading = value;
    notifyListeners();
  }
}
