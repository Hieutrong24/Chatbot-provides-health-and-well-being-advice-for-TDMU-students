import '../repositories/mood_repository.dart';

class DeleteMoodEntry {
  DeleteMoodEntry(this.repository);
  final MoodRepository repository;

  Future<void> call(int index) => repository.delete(index);
}
