import '../../domain/entities/mood_entry_entity.dart';
import '../../domain/repositories/mood_repository.dart';
import '../datasources/mood_local_data_source.dart';
import '../datasources/mood_remote_data_source.dart';

class MoodRepositoryImpl implements MoodRepository {
  MoodRepositoryImpl(this._localDataSource, this._remoteDataSource);

  final MoodLocalDataSource _localDataSource;
  final MoodRemoteDataSource _remoteDataSource;

  @override
  Future<void> delete(int index) => _localDataSource.delete(index);

  @override
  Future<List<MoodEntryEntity>> getHistory() async {
    try {
      final remoteItems = await _remoteDataSource.getHistory();
      if (remoteItems.isNotEmpty) {
        await _localDataSource.overwrite(remoteItems);
        return remoteItems;
      }
    } catch (_) {}
    return _localDataSource.getHistory();
  }

  @override
  Future<void> save(MoodEntryEntity entry) async {
    try {
      final remoteItem = await _remoteDataSource.save(entry);
      await _localDataSource.save(remoteItem);
      return;
    } catch (_) {
      await _localDataSource.save(entry);
    }
  }
}
