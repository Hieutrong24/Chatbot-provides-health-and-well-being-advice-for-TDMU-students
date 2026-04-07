import '../entities/mood_entry_entity.dart';

abstract class MoodRepository {
  Future<void> save(MoodEntryEntity entry);
  Future<List<MoodEntryEntity>> getHistory();
  Future<void> delete(int index);
}
