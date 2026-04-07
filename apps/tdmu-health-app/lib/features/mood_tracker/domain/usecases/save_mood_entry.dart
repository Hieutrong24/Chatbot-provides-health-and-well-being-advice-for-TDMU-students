import '../entities/mood_entry_entity.dart';
import '../repositories/mood_repository.dart';

class SaveMoodEntry {
  SaveMoodEntry(this.repository);
  final MoodRepository repository;

  Future<void> call(MoodEntryEntity entry) => repository.save(entry);
}
