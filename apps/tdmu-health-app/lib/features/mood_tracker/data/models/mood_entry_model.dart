import '../../domain/entities/mood_entry_entity.dart';

class MoodEntryModel extends MoodEntryEntity {
  const MoodEntryModel({
    super.id,
    required super.mood,
    required super.createdAt,
    super.note,
    super.score,
  });

  factory MoodEntryModel.fromRemoteJson(Map<String, dynamic> json) {
    return MoodEntryModel(
      id: json['id']?.toString(),
      mood: json['emotion']?.toString() ?? 'Trung tính',
      note: json['note']?.toString() ?? '',
      score: json['score'] is int ? json['score'] as int : int.tryParse(json['score']?.toString() ?? ''),
      createdAt: DateTime.tryParse(json['created_at']?.toString() ?? '') ?? DateTime.now(),
    );
  }

  factory MoodEntryModel.fromLocalJson(Map<String, dynamic> json) {
    return MoodEntryModel(
      id: json['id']?.toString(),
      mood: json['mood']?.toString() ?? 'Trung tính',
      note: json['note']?.toString() ?? '',
      score: json['score'] is int ? json['score'] as int : int.tryParse(json['score']?.toString() ?? ''),
      createdAt: DateTime.tryParse(json['createdAt']?.toString() ?? '') ?? DateTime.now(),
    );
  }

  Map<String, dynamic> toLocalJson() {
    return {
      'id': id,
      'mood': mood,
      'createdAt': createdAt.toIso8601String(),
      'note': note,
      'score': score,
    };
  }
}
