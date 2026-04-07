class MoodEntryEntity {
  const MoodEntryEntity({
    this.id,
    required this.mood,
    required this.createdAt,
    this.note = '',
    this.score,
  });

  final String? id;
  final String mood;
  final DateTime createdAt;
  final String note;
  final int? score;
}
