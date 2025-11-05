loss, acc = model.evaluate(val_generator)
print(f"Validation Accuracy: {acc*100:.2f}%")