import 'dart:convert';

import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../../domain/entities/mood_entry_entity.dart';
import '../models/mood_entry_model.dart';

class MoodLocalDataSource {
  final SharedPrefsService _prefs = sl<SharedPrefsService>();

  Future<void> save(MoodEntryEntity entry) async {
    final list = await getHistory();
    final updated = [
      ...list,
      MoodEntryModel(
        id: entry.id,
        mood: entry.mood,
        createdAt: entry.createdAt,
        note: entry.note,
        score: entry.score,
      ),
    ].map((e) => e.toLocalJson()).toList(growable: false);
    await _prefs.setString(StorageKeys.moodEntries, jsonEncode(updated));
  }

  Future<void> overwrite(List<MoodEntryEntity> entries) async {
    final encoded = entries
        .map(
          (entry) => MoodEntryModel(
            id: entry.id,
            mood: entry.mood,
            createdAt: entry.createdAt,
            note: entry.note,
            score: entry.score,
          ).toLocalJson(),
        )
        .toList(growable: false);
    await _prefs.setString(StorageKeys.moodEntries, jsonEncode(encoded));
  }

  Future<List<MoodEntryModel>> getHistory() async {
    final raw = await _prefs.getString(StorageKeys.moodEntries);
    if (raw == null || raw.isEmpty) {
      return const <MoodEntryModel>[];
    }
    final decoded = jsonDecode(raw) as List<dynamic>;
    return decoded
        .whereType<Map>()
        .map((item) => MoodEntryModel.fromLocalJson(item.cast<String, dynamic>()))
        .toList(growable: false);
  }

  Future<void> delete(int index) async {
    final list = await getHistory();
    if (index < 0 || index >= list.length) {
      return;
    }
    final mutable = list.toList();
    mutable.removeAt(index);
    await overwrite(mutable);
  }
}
