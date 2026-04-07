import '../../domain/entities/emergency_contact_entity.dart';
import '../../domain/repositories/emergency_repository.dart';
import '../datasources/emergency_local_data_source.dart';

class EmergencyRepositoryImpl implements EmergencyRepository {
  EmergencyRepositoryImpl(this._localDataSource);

  final EmergencyLocalDataSource _localDataSource;

  @override
  List<EmergencyContactEntity> getContacts() => _localDataSource.getContacts();
}
