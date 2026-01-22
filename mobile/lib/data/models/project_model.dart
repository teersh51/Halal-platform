class ProjectModel {
  final String id;
  final String ownerId;
  final String title;
  final String description;
  final String? category;
  final double fundingGoal;
  final double platformParticipation;
  final double totalRaised;
  final DateTime startDate;
  final DateTime? endDate;
  final String status;
  final DateTime createdAt;

  ProjectModel({
    required this.id,
    required this.ownerId,
    required this.title,
    required this.description,
    this.category,
    required this.fundingGoal,
    required this.platformParticipation,
    required this.totalRaised,
    required this.startDate,
    this.endDate,
    required this.status,
    required this.createdAt,
  });

  factory ProjectModel.fromJson(Map<String, dynamic> json) {
    return ProjectModel(
      id: json['id'],
      ownerId: json['owner_id'],
      title: json['title'],
      description: json['description'],
      category: json['category'],
      fundingGoal: double.parse(json['funding_goal'].toString()),
      platformParticipation: double.parse(json['platform_participation'].toString()),
      totalRaised: double.parse(json['total_raised'].toString()),
      startDate: DateTime.parse(json['start_date']),
      endDate: json['end_date'] != null ? DateTime.parse(json['end_date']) : null,
      status: json['status'],
      createdAt: DateTime.parse(json['created_at']),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'owner_id': ownerId,
      'title': title,
      'description': description,
      'category': category,
      'funding_goal': fundingGoal,
      'platform_participation': platformParticipation,
      'total_raised': totalRaised,
      'start_date': startDate.toIso8601String(),
      'end_date': endDate?.toIso8601String(),
      'status': status,
      'created_at': createdAt.toIso8601String(),
    };
  }

  double get completionPercentage {
    if (fundingGoal == 0) return 0;
    return (totalRaised / fundingGoal).clamp(0.0, 1.0);
  }
}
