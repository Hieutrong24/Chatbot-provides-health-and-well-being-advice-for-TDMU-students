import '../../domain/repositories/splash_repository.dart';
import '../datasources/splash_local_data_source.dart';

class SplashRepositoryImpl implements SplashRepository {
  SplashRepositoryImpl(this._localDataSource);

  final SplashLocalDataSource _localDataSource;

  @override
  Future<bool> hasAcceptedConsent() => _localDataSource.hasAcceptedConsent();

  @override
  Future<bool> hasStoredSession() => _localDataSource.hasStoredSession();
}
