import 'package:halal_investment_platform/core/constants/api_constants.dart';
import 'package:halal_investment_platform/data/models/project_model.dart';
import 'package:halal_investment_platform/data/services/api_service.dart';

class ProjectRepository {
  final ApiService _apiService = ApiService();

  Future<List<ProjectModel>> getProjects({
    int page = 1,
    int pageSize = 10,
    String? status,
    String? category,
    String? search,
  }) async {
    final queryParams = <String, String>{
      'page': page.toString(),
      'page_size': pageSize.toString(),
    };
    
    if (status != null) queryParams['status'] = status;
    if (category != null) queryParams['category'] = category;
    if (search != null) queryParams['search'] = search;

    final queryString = Uri(queryParameters: queryParams).query;
    final endpoint = '${ApiConstants.projects}?$queryString';

    final response = await _apiService.get(endpoint);
    
    if (response != null && response['projects'] != null) {
      return (response['projects'] as List)
          .map((p) => ProjectModel.fromJson(p))
          .toList();
    }
    return [];
  }

  Future<ProjectModel> getProjectDetails(String id) async {
    final response = await _apiService.get('${ApiConstants.projects}/$id');
    return ProjectModel.fromJson(response);
  }

  Future<ProjectModel> createProject(Map<String, dynamic> projectData) async {
    final response = await _apiService.post(
      ApiConstants.projects,
      body: projectData,
    );
    return ProjectModel.fromJson(response);
  }
}
