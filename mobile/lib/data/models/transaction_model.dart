class TransactionModel {
  final String id;
  final String? projectId; // Made optional as some transactions might not be project-specific
  final String actionType;
  final String description;
  final DateTime createdAt;

  TransactionModel({
    required this.id,
    this.projectId,
    required this.actionType,
    required this.description,
    required this.createdAt,
  });

  factory TransactionModel.fromJson(Map<String, dynamic> json) {
    return TransactionModel(
      id: json['id'],
      projectId: json['project_id'],
      actionType: json['action_type'],
      description: json['description'] ?? '',
      createdAt: DateTime.parse(json['created_at']),
    );
  }

  bool get isCredit => actionType.contains('return') || actionType.contains('profit');
}
