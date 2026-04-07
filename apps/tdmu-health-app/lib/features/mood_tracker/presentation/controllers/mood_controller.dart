import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/mood_entry_entity.dart';
import '../../domain/repositories/mood_repository.dart';

final moodControllerProvider = StateNotifierProvider<MoodController, AsyncValue<List<MoodEntryEntity>>>(
  (ref) => MoodController(sl<MoodRepository>())..load(),
);

class MoodController extends StateNotifier<AsyncValue<List<MoodEntryEntity>>> {
  MoodController(this.repository) : super(const AsyncValue.loading());

  final MoodRepository repository;

  Future<void> load() async {
    state = AsyncValue.data(await repository.getHistory());
  }

  Future<void> save(String mood, {String note = ''}) async {
    await repository.save(MoodEntryEntity(mood: mood, createdAt: DateTime.now(), note: note));
    await load();
  }

  Future<void> delete(int index) async {
    await repository.delete(index);
    await load();
  }
}
