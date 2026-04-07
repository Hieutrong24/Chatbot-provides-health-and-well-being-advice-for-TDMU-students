import '../../domain/entities/home_dashboard_entity.dart';

class HomeDashboardModel extends HomeDashboardEntity {
  const HomeDashboardModel({
    required super.summary,
    required super.status,
    required super.riskLevel,
    required super.score,
    required super.recommendations,
  });

  factory HomeDashboardModel.fromJson(Map<String, dynamic> json) {
    final score = (json['wellbeing_score'] as num?)?.toDouble() ?? 0;
    final recommendations = (json['recommendations'] as List?)
            ?.map((item) => item.toString())
            .where((item) => item.trim().isNotEmpty)
            .toList(growable: false) ??
        const <String>[];

    final status = json['wellbeing_status']?.toString() ?? 'unknown';
    final riskLevel = json['risk_level']?.toString() ?? 'none';

    return HomeDashboardModel(
      summary: _buildSummary(score: score, status: status, riskLevel: riskLevel),
      status: status,
      riskLevel: riskLevel,
      score: score,
      recommendations: recommendations,
    );
  }

  factory HomeDashboardModel.fallback() {
    return const HomeDashboardModel(
      summary: 'Hôm nay là một ngày tốt để bắt đầu bằng một nhịp thở sâu, ghi nhận cảm xúc và tìm kiếm hỗ trợ khi cần.',
      status: 'unknown',
      riskLevel: 'none',
      score: 0,
      recommendations: [
        'Bắt đầu bằng một nhịp thở sâu và kiểm tra cảm xúc hiện tại.',
        'Nếu thấy quá tải, hãy chuyển sang trang tài nguyên hoặc hỗ trợ khẩn cấp.',
      ],
    );
  }

  static String _buildSummary({
    required double score,
    required String status,
    required String riskLevel,
  }) {
    if (status == 'stable' && riskLevel == 'none') {
      return 'Bạn đang ở trạng thái khá ổn định. Hãy duy trì nhịp sinh hoạt đều và tiếp tục theo dõi cảm xúc mỗi ngày.';
    }
    if (status == 'monitor' || riskLevel == 'medium') {
      return 'Hệ thống ghi nhận bạn nên theo dõi thêm sức khỏe tinh thần trong vài ngày tới và ưu tiên nghỉ ngơi ngắn.';
    }
    if (status == 'needs-support' || riskLevel == 'high' || riskLevel == 'critical') {
      return 'Bạn có dấu hiệu cần thêm hỗ trợ. Hãy cân nhắc trao đổi với người tin cậy hoặc dùng mục hỗ trợ khẩn cấp.';
    }
    if (score > 0) {
      return 'Điểm wellbeing hiện tại đã được cập nhật. Bạn có thể xem khuyến nghị phù hợp ngay trên trang chủ.';
    }
    return 'Hôm nay là một ngày tốt để bắt đầu bằng một nhịp thở sâu, ghi nhận cảm xúc và tìm kiếm hỗ trợ khi cần.';
  }
}
