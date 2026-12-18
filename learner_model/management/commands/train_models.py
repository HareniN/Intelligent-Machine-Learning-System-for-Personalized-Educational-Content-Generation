from django.core.management.base import BaseCommand
from learner_model.ml_models import train_and_evaluate_models


class Command(BaseCommand):
    help = "Train ML models (Random Forest, Decision Tree, K-Means, Regressor) and save metrics to results.json"

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Training personalized learning ML models..."))
        results = train_and_evaluate_models(save_results=True)

        rf = results["random_forest"]
        dt = results["decision_tree"]
        reg = results["regression"]
        km = results["kmeans_clustering"]

        self.stdout.write(self.style.SUCCESS("\n=== Random Forest Classifier ==="))
        self.stdout.write(f"Accuracy : {rf['accuracy']:.4f}")
        self.stdout.write(f"Precision: {rf['precision']:.4f}")
        self.stdout.write(f"Recall   : {rf['recall']:.4f}")
        self.stdout.write(f"F1 Score : {rf['f1']:.4f}")
        self.stdout.write(f"Labels   : {rf['labels']}")
        self.stdout.write(f"Confusion Matrix:\n{rf['confusion_matrix']}")

        self.stdout.write(self.style.SUCCESS("\n=== Decision Tree Classifier (Comparison) ==="))
        self.stdout.write(f"Accuracy : {dt['accuracy']:.4f}")
        self.stdout.write(f"Precision: {dt['precision']:.4f}")
        self.stdout.write(f"Recall   : {dt['recall']:.4f}")
        self.stdout.write(f"F1 Score : {dt['f1']:.4f}")
        self.stdout.write(f"Confusion Matrix:\n{dt['confusion_matrix']}")

        self.stdout.write(self.style.SUCCESS("\n=== Next Score Regressor ==="))
        self.stdout.write(f"RMSE: {reg['rmse']:.4f} | MAE: {reg['mae']:.4f} | R2: {reg['r2']:.4f}")

        self.stdout.write(self.style.SUCCESS("\n=== K-Means Learner Clustering ==="))
        self.stdout.write(f"Clusters: {km['n_clusters']} | Inertia: {km['inertia']:.4f}")
        for name, info in km["clusters"].items():
            self.stdout.write(f"  - {name}: {info['count']} learners (avg proficiency={info['avg_proficiency']:.2f})")

        self.stdout.write(self.style.SUCCESS("\nModels saved via joblib and metrics written to results.json."))
