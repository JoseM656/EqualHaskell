APP_NAME = equalhaskell
INSTALL_DIR = /usr/local/lib/$(APP_NAME)
BIN_DIR = /usr/local/bin

all:
	@echo "Run 'sudo make install' to install EqualHaskell."

install:
	# Create directories
	mkdir -p $(INSTALL_DIR)/cli
	mkdir -p $(INSTALL_DIR)/lib

	# Copy Python's files
	cp -r cli/*.py $(INSTALL_DIR)/cli/
	cp main.py $(INSTALL_DIR)/

	# Copy Haskell binary 
	cp compareText $(INSTALL_DIR)/

	# Copy libraries
	cp -r lib/* $(INSTALL_DIR)/lib/

	# Install executable in: /usr/local/bin
	# Rename and give permissions
	cp main.py $(BIN_DIR)/$(APP_NAME)
	chmod +x $(BIN_DIR)/$(APP_NAME)

uninstall:
	rm -rf $(INSTALL_DIR)
	rm -f $(BIN_DIR)/$(APP_NAME)
