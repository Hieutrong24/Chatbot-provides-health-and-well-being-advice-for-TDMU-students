import 'package:dio/dio.dart';

import '../../../../core/network/dio_client.dart';
import '../../domain/entities/mood_entry_entity.dart';
import '../models/mood_entry_model.dart';

class MoodRemoteDataSource {
  MoodRemoteDataSource({required DioClient dioClient}) : _dio = dioClient.dio;

  final Dio _dio;

  Future<MoodEntryModel> save(MoodEntryEntity entry) async {
    try {
      final response = await _dio.post(
        '/mood/entries',
        data: {
          'emotion': entry.mood,
          'score': entry.score ?? _mapMoodToScore(entry.mood),
          'note': entry.note,
        },
      );
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể lưu check-in tâm trạng.');
      }
      return MoodEntryModel.fromRemoteJson(_asMap(body['data']));
    } on DioException catch (error) {
      throw Exception(_readableErrorMessage(error));
    }
  }

  Future<List<MoodEntryModel>> getHistory() async {
    try {
      final response = await _dio.get('/mood/entries');
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể lấy lịch sử tâm trạng.');
      }
      final data = _asMap(body['data']);
      final items = data['items'];
      if (items is! List) {
        return const <MoodEntryModel>[];
      }
      return items.map((item) => MoodEntryModel.fromRemoteJson(_asMap(item))).toList(growable: false);
    } on DioException catch (error) {
      throw Exception(_readableErrorMessage(error));
    }
  }

  int _mapMoodToScore(String mood) {
    final normalized = mood.trim().toLowerCase();
    if (normalized.contains('rất tốt') || normalized.contains('tuyệt') || normalized.contains('vui')) {
      return 9;
    }
    if (normalized.contains('ổn') || normalized.contains('bình tĩnh') || normalized.contains('okay')) {
      return 7;
    }
    if (normalized.contains('mệt') || normalized.contains('buồn')) {
      return 4;
    }
    if (normalized.contains('căng') || normalized.contains('lo')) {
      return 3;
    }
    return 5;
  }

  Map<String, dynamic> _asMap(Object? value) {
    if (value is Map<String, dynamic>) {
      return value;
    }
    if (value is Map) {
      return value.map((key, value) => MapEntry(key.toString(), value));
    }
    return <String, dynamic>{};
  }

  String _readableErrorMessage(DioException error) {
    if (error.type == DioExceptionType.connectionError ||
        error.type == DioExceptionType.connectionTimeout ||
        error.type == DioExceptionType.receiveTimeout ||
        error.type == DioExceptionType.sendTimeout) {
      return 'Không kết nối được dịch vụ mood từ API Gateway.';
    }
    final data = error.response?.data;
    if (data is Map && data['message'] != null) {
      return data['message'].toString();
    }
    return 'Không thể xử lý check-in tâm trạng.';
  }
}
