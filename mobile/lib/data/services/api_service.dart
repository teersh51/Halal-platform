import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:halal_investment_platform/core/constants/api_constants.dart';

class ApiService {
  final _storage = const FlutterSecureStorage();
  
  Future<String?> get _token async => await _storage.read(key: 'jwt_token');

  Map<String, String> _headers(String? token) {
    return {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      if (token != null) 'Authorization': 'Bearer $token',
    };
  }

  Future<dynamic> get(String endpoint) async {
    final token = await _token;
    final url = Uri.parse('${ApiConstants.baseUrl}$endpoint');
    
    try {
      final response = await http.get(url, headers: _headers(token));
      return _handleResponse(response);
    } on SocketException {
      throw Exception('No internet connection');
    } catch (e) {
      throw Exception('An error occurred: $e');
    }
  }

  Future<dynamic> post(String endpoint, {Map<String, dynamic>? body}) async {
    final token = await _token;
    final url = Uri.parse('${ApiConstants.baseUrl}$endpoint');
    
    try {
      final response = await http.post(
        url, 
        headers: _headers(token),
        body: body != null ? jsonEncode(body) : null,
      );
      return _handleResponse(response);
    } on SocketException {
      throw Exception('No internet connection');
    } catch (e) {
      throw Exception('An error occurred: $e');
    }
  }

  Future<dynamic> postUrlEncoded(String endpoint, Map<String, String> body) async {
    // For OAuth/Login endpoints that require x-www-form-urlencoded
    final url = Uri.parse('${ApiConstants.baseUrl}$endpoint');
    
    try {
      final response = await http.post(
        url, 
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
          'Accept': 'application/json',
        },
        body: body,
      );
      return _handleResponse(response);
    } catch (e) {
      throw Exception('An error occurred: $e');
    }
  }

  Future<dynamic> put(String endpoint, Map<String, dynamic> body) async {
    final token = await _token;
    final url = Uri.parse('${ApiConstants.baseUrl}$endpoint');
    
    try {
      final response = await http.put(
        url, 
        headers: _headers(token),
        body: jsonEncode(body),
      );
      return _handleResponse(response);
    } catch (e) {
      throw Exception('An error occurred: $e');
    }
  }

  Future<dynamic> delete(String endpoint) async {
    final token = await _token;
    final url = Uri.parse('${ApiConstants.baseUrl}$endpoint');
    
    try {
      final response = await http.delete(url, headers: _headers(token));
      return _handleResponse(response);
    } catch (e) {
      throw Exception('An error occurred: $e');
    }
  }

  dynamic _handleResponse(http.Response response) {
    if (response.statusCode >= 200 && response.statusCode < 300) {
      if (response.body.isNotEmpty) {
        return jsonDecode(response.body);
      }
      return null;
    } else {
      dynamic errorBody;
      try {
        errorBody = jsonDecode(response.body);
      } catch (_) {
        errorBody = {'detail': 'Unknown error occurred'};
      }
      
      final message = errorBody['detail'] ?? 'Request failed with status: ${response.statusCode}';
      throw HttpException(message);
    }
  }
}

class HttpException implements Exception {
  final String message;
  HttpException(this.message);
  @override
  String toString() => message;
}
