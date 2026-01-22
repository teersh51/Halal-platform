import 'package:flutter/material.dart';
import 'package:halal_investment_platform/data/models/project_model.dart';
import 'package:halal_investment_platform/data/repositories/project_repository.dart';

class ProjectProvider extends ChangeNotifier {
  final ProjectRepository _repository = ProjectRepository();
  
  List<ProjectModel> _projects = [];
  ProjectModel? _selectedProject;
  bool _isLoading = false;
  String? _error;

  List<ProjectModel> get projects => _projects;
  ProjectModel? get selectedProject => _selectedProject;
  bool get isLoading => _isLoading;
  String? get error => _error;

  Future<void> fetchProjects({bool refresh = false}) async {
    if (_projects.isNotEmpty && !refresh) return;

    _setLoading(true);
    _error = null;

    try {
      _projects = await _repository.getProjects();
    } catch (e) {
      _error = e.toString().replaceAll('Exception: ', '');
    } finally {
      _setLoading(false);
    }
  }

  Future<void> fetchProjectDetails(String id) async {
    _setLoading(true);
    _error = null;
    
    try {
      _selectedProject = await _repository.getProjectDetails(id);
    } catch (e) {
      _error = e.toString().replaceAll('Exception: ', '');
    } finally {
      _setLoading(false);
    }
  }

  void _setLoading(bool value) {
    _isLoading = value;
    notifyListeners();
  }
}
