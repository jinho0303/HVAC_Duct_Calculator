import math

def calculate_duct():
	print("=" * 50)
	print("          HVAC DUCT CALCULATOR")
	print("          공조 덕트 계산 프로그램")
	print("=" * 50)

	try:
		# 1. 사용자 입력
		airflow = float(input("풍량을 입력하세요 (CMH): "))
		width = float(input("덕트 가로 길이를 입력하세요 (mm): "))
		height = float(input("덕트 세로 길이를 입력하세요 (mm): "))
		length = float(input("덕트 길이를 입력하세요 (m): "))

		# 2. 입력값 검증
		if airflow <= 0 or width <= 0 or height <= 0 or length <= 0:
			print("\n오류: 모든 입력값은 0보다 커야 합니다.")
			return

		# 3. 단위 변환
		w = width / 1000
		h = height / 1000

		# 4. 단면적 계산
		area = w * h

		# 5. 풍량 변환 (CMH -> m3/s)
		flow = airflow / 3600

		# 6. 풍속 계산
		velocity = flow / area

		# 7. 수력직경 계산
		hydraulic_diameter = (2 * w * h) / (w + h)

		# 8. 공기 물성치 (약 20도 기준)
		density = 1.2
		viscosity = 1.81e-5
		roughness = 0.00015

		# 9. 레이놀즈수 계산
		reynolds = (
			density * velocity * hydraulic_diameter
		) / viscosity

		# 10. 마찰계수 계산
		if reynolds < 2300:
			friction = 64 / reynolds
			flow_type = "층류"
		else:
			friction = 0.25 / (
				math.log10(
					roughness / (3.7 * hydraulic_diameter)
					+ 5.74 / (reynolds ** 0.9)
				) ** 2
			)
			flow_type = "난류"

		# 11. 직관 압력손실 계산
		pressure_loss = (
			friction
			* (length / hydraulic_diameter)
			* (density * velocity ** 2 / 2)
		)

		# 12. 결과 출력
		print("\n" + "=" * 50)
		print("               계산 결과")
		print("=" * 50)

		print(f"풍량             : {airflow:.2f} CMH")
		print(f"덕트 가로        : {width:.0f} mm")
		print(f"덕트 세로        : {height:.0f} mm")
		print(f"덕트 길이        : {length:.2f} m")

		print("-" * 50)

		print(f"단면적           : {area:.4f} m²")
		print(f"풍속             : {velocity:.2f} m/s")
		print(f"수력직경         : {hydraulic_diameter:.4f} m")
		print(f"레이놀즈수       : {reynolds:.0f}")
		print(f"유동 상태        : {flow_type}")
		print(f"마찰계수         : {friction:.4f}")

		print("-" * 50)

		print(f"직관 압력손실    : {pressure_loss:.2f} Pa")
		print("=" * 50)

	except ValueError:
		print("\n오류: 숫자만 입력해 주세요.")

	except ZeroDivisionError:
		print("\n오류: 계산 중 0으로 나누기가 발생했습니다.")


# 프로그램 실행
if __name__ == "__main__":
	calculate_duct()
