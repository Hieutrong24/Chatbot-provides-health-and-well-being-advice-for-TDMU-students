import '../../domain/entities/wellbeing_insight_entity.dart';
import '../../domain/entities/wellbeing_question_entity.dart';
import '../../domain/repositories/wellbeing_repository.dart';
import '../datasources/wellbeing_local_data_source.dart';
import '../datasources/wellbeing_remote_data_source.dart';

class WellbeingRepositoryImpl implements WellbeingRepository {
  WellbeingRepositoryImpl(this._localDataSource, this._remoteDataSource);

  final WellbeingLocalDataSource _localDataSource;
  final WellbeingRemoteDataSource _remoteDataSource;

  @override
  List<WellbeingQuestionEntity> getQuestions() => _localDataSource.getQuestions();

  @override
  Future<WellbeingInsightEntity?> getLatestInsight() async {
    try {
      return await _remoteDataSource.getLatestInsight();
    } catch (_) {
      return null;
    }
  }
}
