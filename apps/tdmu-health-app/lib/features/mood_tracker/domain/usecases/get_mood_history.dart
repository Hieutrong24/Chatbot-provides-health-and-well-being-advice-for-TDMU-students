import '../entities/mood_entry_entity.dart';
import '../repositories/mood_repository.dart';

class GetMoodHistory {
  GetMoodHistory(this.repository);
  final MoodRepository repository;

  Future<List<MoodEntryEntity>> call() => repository.getHistory();
}
